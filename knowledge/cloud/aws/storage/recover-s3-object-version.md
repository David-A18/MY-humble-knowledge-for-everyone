---
type: How-to Guide
title: Recover an earlier S3 object version to a local file
description: Identify a delete marker, find an earlier version, and download it for verification.
tags: [aws, s3, backup, recovery]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: markers
    resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html
    title: Amazon S3 managing delete markers
  - id: versions
    resource: https://docs.aws.amazon.com/cli/latest/reference/s3api/list-object-versions.html
    title: AWS CLI list-object-versions
  - id: download
    resource: https://docs.aws.amazon.com/cli/latest/reference/s3api/get-object.html
    title: AWS CLI get-object
  - id: archive-restore
    resource: https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html
    title: Amazon S3 archived object recovery
---

# Recover an earlier S3 object version to a local file

Use this procedure when a key in a versioned S3 general-purpose bucket
has a delete marker or you need to inspect an older version. A delete marker
can hide a key from ordinary reads while earlier object versions remain
available. This procedure leaves the versions in S3 intact.[^markers][^download]

## Identify the exact key and version

Set `BUCKET` and `KEY` to the bucket name and the complete object key.
Listing versions requires `s3:ListBucketVersions` on the bucket.[^versions]

```bash
aws s3api list-object-versions --bucket "$BUCKET" --prefix "$KEY"
```

Inspect both `Versions` and `DeleteMarkers`. A prefix can match neighboring
keys, so compare the full `Key` before selecting a `VersionId`. Use
`IsLatest` to identify the current entry. Select an object version from
`Versions` using the recovery point you need.[^versions]

## Download and verify

Set `VERSION_ID` to the selected object version. Use a new local destination
in a directory approved for the object's data. The version-specific read
requires `s3:GetObjectVersion`. For an object encrypted with AWS KMS, check
the key permissions documented for the download operation.[^download]

```bash
aws s3api get-object --bucket "$BUCKET" --key "$KEY" \
  --version-id "$VERSION_ID" ./recovered-object
```

Check the returned version and validate the file against a trusted checksum
or the application's expected file format. If no suitable version appears,
check backups or replicas and their retention. Verify those copies before
changing the live key.[^versions][^download]

## If S3 reports an archived version

An archived version can appear in the listing while S3 still cannot return
its bytes. If the download returns `InvalidObjectState`, check the storage
class and archive status of the selected version. Follow the AWS restore
procedure for that version before retrying the download.[^download][^archive-restore]

For Glacier Flexible Retrieval and Deep Archive, the restore makes a
temporary readable copy. For the Intelligent-Tiering archive tiers, the
restore moves the object back to the Frequent Access tier. Check restore
status before downloading. For a temporary copy, finish verification
before the restore expires.[^archive-restore]

Requesting an archive restore is a separate S3 operation and can incur
charges. Check the applicable retrieval option and timing before
requesting one.[^archive-restore]

## Related links

- [AWS storage](index.md)
- [AWS](../index.md)
- [Knowledge home](../../../index.md)

[^markers]: [Amazon S3 managing delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html)
[^versions]: [AWS CLI list-object-versions](https://docs.aws.amazon.com/cli/latest/reference/s3api/list-object-versions.html)
[^download]: [AWS CLI get-object](https://docs.aws.amazon.com/cli/latest/reference/s3api/get-object.html)
[^archive-restore]: [Amazon S3 archived object recovery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html)
