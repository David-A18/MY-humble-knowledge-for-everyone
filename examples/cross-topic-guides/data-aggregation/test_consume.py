"""Kafka offset ordering contract; requires the pinned kafka-python dependency."""
from contextlib import redirect_stdout
from io import StringIO
import json
from types import SimpleNamespace
import unittest
from aggregate import Aggregator
from consume import consume
from consume import consume_with_recovery
from kafka.errors import CommitFailedError, KafkaTimeoutError, NoBrokersAvailable, TopicAuthorizationFailedError

class FakeConsumer:
    def __init__(self, messages, fail=False):
        self.messages, self.commits, self.fail = messages, [], fail
        self.closed = False
    def __iter__(self):
        return iter(self.messages)
    def commit(self, positions):
        self.commits.append(positions)
        if self.fail:
            if isinstance(self.fail, Exception):
                raise self.fail
            raise RuntimeError('simulated offset-commit failure')
    def close(self, **options):
        assert options['autocommit'] is False
        self.closed = True

def message(offset, identity='a'):
    event={'id':identity,'ts':10,'region':'eu','amount_cents':100}
    return SimpleNamespace(topic='orders',partition=0,offset=offset,value=json.dumps(event).encode())

class OffsetContracts(unittest.TestCase):
    def test_only_processed_offsets_are_committed(self):
        state=Aggregator(':memory:')
        consumer=FakeConsumer([message(0),message(1,'b')])
        try:
            with redirect_stdout(StringIO()):
                consume(consumer,state)
            self.assertEqual([next(iter(x.values())).offset for x in consumer.commits],[1,2])
        finally:
            state.close()


class RecoveryContracts(unittest.TestCase):
    def test_startup_and_commit_failure_recreate_client_without_double_counting(self):
        state = Aggregator(':memory:')
        first = FakeConsumer([message(0)], fail=KafkaTimeoutError())
        second = FakeConsumer([message(0)])
        attempts = iter([NoBrokersAvailable(), first, second])
        delays = []
        def factory():
            result = next(attempts)
            if isinstance(result, Exception):
                raise result
            return result
        try:
            with redirect_stdout(StringIO()):
                consume_with_recovery(factory, state, pause=delays.append)
            self.assertEqual(delays, [1, 1])
            self.assertTrue(first.closed and second.closed)
            self.assertEqual(state.snapshot()['totals'][0]['count'], 1)
            self.assertEqual(next(iter(second.commits[0].values())).offset, 1)
        finally:
            state.close()

    def test_failed_group_commit_rejoins_before_replay(self):
        state = Aggregator(':memory:')
        clients = [FakeConsumer([message(0)], fail=CommitFailedError()), FakeConsumer([message(0)])]
        attempts = iter(clients)
        try:
            with redirect_stdout(StringIO()):
                consume_with_recovery(lambda: next(attempts), state, pause=lambda seconds: None)
            self.assertTrue(all(c.closed for c in clients))
            self.assertEqual(state.snapshot()['totals'][0]['count'], 1)
        finally:
            state.close()

    def test_authorization_and_invalid_input_stop_without_retry(self):
        invalid = message(0)
        invalid.value = b'not-json'
        for client, error in [(FakeConsumer([message(0)], fail=TopicAuthorizationFailedError()), TopicAuthorizationFailedError),
                              (FakeConsumer([invalid]), ValueError)]:
            with self.subTest(error=error.__name__):
                state = Aggregator(':memory:')
                try:
                    with self.assertRaises(error):
                        consume_with_recovery(lambda: client, state,
                                              pause=lambda seconds: self.fail('fatal error retried'))
                    self.assertTrue(client.closed)
                finally:
                    state.close()

    def test_replay_after_commit_failure_does_not_double_count(self):
        state=Aggregator(':memory:')
        try:
            with self.assertRaises(RuntimeError):
                consume(FakeConsumer([message(0)],fail=True),state)
            with redirect_stdout(StringIO()):
                consume(FakeConsumer([message(0)]),state)
            self.assertEqual(state.snapshot()['totals'][0]['count'],1)
        finally:
            state.close()

if __name__=='__main__':
    unittest.main()
