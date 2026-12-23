# akeyless.ClmDiscoverSchedule

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cronExpression** | **String** | Runs the discovery on this schedule in UTC: a standard five-field cron expression, at most once every 24 hours. Use this or --frequency | [optional] 
**destinationPath** | **String** | The folder where the results will be saved | [optional] 
**excludeHosts** | **String** | A comma separated list of IP addresses, CIDR ranges, or DNS names to exclude from the scan | [optional] 
**expirationEventIn** | **[String]** | How many days before the expiration of the certificate would you like to be notified. | [optional] 
**frequency** | **String** | How often the discovery runs, at 00:00 UTC: daily, weekly (Sunday) or monthly (the 1st). Use this or --cron-expression | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**name** | **String** | The name of the scheduled discovery (a Gateway migration of type certificate) | 
**ports** | **String** | A comma separated list of port ranges Examples: \&quot;80,443\&quot; or \&quot;80,443,8080-8090\&quot; or \&quot;443\&quot; | [optional] [default to &#39;443&#39;]
**protectionKey** | **String** | The name of the key that protects the certificate value | [optional] 
**scope** | **String** | The kind of the targets: cidr, ip-range or dns-list. When empty, any mix of IPs, CIDRs and DNS names is accepted | [optional] 
**targets** | **String** | A comma separated list of IPs, CIDR ranges, or DNS names to discover | [optional] 
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 


