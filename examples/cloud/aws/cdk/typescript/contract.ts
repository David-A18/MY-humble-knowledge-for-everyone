import { Template, Match } from "aws-cdk-lib/assertions";

/** Check this lab's declared bucket and complete TLS-deny contract. */
export function assertContract(template: Template): void {
  template.resourceCountIs("AWS::S3::Bucket", 1);
  template.resourceCountIs("AWS::S3::BucketPolicy", 1);
  const bucketId = Object.keys(template.findResources("AWS::S3::Bucket"))[0];
  const bucketArn = { "Fn::GetAtt": [bucketId, "Arn"] };

  template.hasResourceProperties("AWS::S3::Bucket", {
    BucketEncryption: { ServerSideEncryptionConfiguration: [
      { ServerSideEncryptionByDefault: { SSEAlgorithm: "AES256" } }] },
    PublicAccessBlockConfiguration: {
      BlockPublicAcls: true, BlockPublicPolicy: true,
      IgnorePublicAcls: true, RestrictPublicBuckets: true,
    },
    VersioningConfiguration: { Status: "Enabled" },
  });
  template.hasResource("AWS::S3::Bucket", {
    DeletionPolicy: "Retain", UpdateReplacePolicy: "Retain",
  });
  template.hasResourceProperties("AWS::S3::BucketPolicy", {
    Bucket: { Ref: bucketId },
    PolicyDocument: {
      Version: "2012-10-17",
      Statement: Match.arrayWith([Match.objectEquals({
        Effect: "Deny", Action: "s3:*", Principal: { AWS: "*" },
        Resource: [bucketArn, { "Fn::Join": ["", [bucketArn, "/*"]] }],
        Condition: { Bool: { "aws:SecureTransport": "false" } },
      })]),
    },
  });
}
