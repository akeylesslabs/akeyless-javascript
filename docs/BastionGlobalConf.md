# akeyless.BastionGlobalConf

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allowedAccessIds** | **[String]** | Access IDs allowed to open a Remote Access session. An empty list allows every caller that passes RBAC | [optional] 
**allowedBastionUrls** | **[String]** |  | [optional] 
**allowedSshUrl** | **String** |  | [optional] 
**blockedAccessIds** | **[String]** | Access IDs refused a Remote Access session, even when allowed | [optional] 
**defaultSessionTtlMinutes** | **Number** |  | [optional] 
**legacySigningAlg** | **Boolean** |  | [optional] 
**rdpUsernameSubClaim** | **String** |  | [optional] 
**sshUsernameSubClaim** | **String** |  | [optional] 


