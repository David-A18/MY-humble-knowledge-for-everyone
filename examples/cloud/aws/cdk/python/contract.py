"""Check this lab's declared bucket and complete TLS-deny contract."""
from aws_cdk.assertions import Template, Match


def assert_contract(template: Template):
    template.resource_count_is("AWS::S3::Bucket", 1)
    template.resource_count_is("AWS::S3::BucketPolicy", 1)
    bucket_id = next(iter(template.find_resources("AWS::S3::Bucket")))
    bucket_arn = {"Fn::GetAtt": [bucket_id, "Arn"]}
    template.has_resource_properties("AWS::S3::Bucket", {
        "BucketEncryption": {"ServerSideEncryptionConfiguration": [
            {"ServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}}]},
        "PublicAccessBlockConfiguration": {
            "BlockPublicAcls": True, "BlockPublicPolicy": True,
            "IgnorePublicAcls": True, "RestrictPublicBuckets": True,
        },
        "VersioningConfiguration": {"Status": "Enabled"},
    })
    template.has_resource("AWS::S3::Bucket", {
        "DeletionPolicy": "Retain", "UpdateReplacePolicy": "Retain",
    })
    template.has_resource_properties("AWS::S3::BucketPolicy", {
        "Bucket": {"Ref": bucket_id},
        "PolicyDocument": {
            "Version": "2012-10-17",
            "Statement": Match.array_with([Match.object_equals({
                "Effect": "Deny", "Action": "s3:*", "Principal": {"AWS": "*"},
                "Resource": [bucket_arn, {"Fn::Join": ["", [bucket_arn, "/*"]]}],
                "Condition": {"Bool": {"aws:SecureTransport": "false"}},
            })]),
        },
    })
