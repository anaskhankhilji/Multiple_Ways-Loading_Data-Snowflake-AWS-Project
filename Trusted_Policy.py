#--======================
# ROLE trust policy
# --======================


{
	"Version": "2012-10-17",
	"Statement": [
		{
			"Effect": "Allow",
			"Principal": {
				"AWS": "arn:aws:s3::8673980286:role/snowflake-loading-data"
			},
			"Action": "sts:AssumeRole",
			"Condition": {
				"StringEquals": {
					"sts:ExternalId": "920923289232"		}
			}
		}
	]
}
