# akeyless.AuthMethodUpdateUniversalIdentity

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accessExpires** | **Number** | Access expiration date in Unix timestamp (select 0 for access without expiry date) | [optional] [default to 0]
**addTag** | **[String]** | List of the new tags that will be attached to this object | [optional] 
**allowedClientType** | **[String]** | limit the auth method usage for specific client types [cli,ui,gateway-admin,sdk,mobile,extension] | [optional] 
**auditLogsClaims** | **[String]** | Subclaims to include in audit logs, e.g \&quot;--audit-logs-claims email --audit-logs-claims username\&quot; | [optional] 
**boundIps** | **[String]** | A CIDR whitelist with the IPs that the access is restricted to | [optional] 
**childTtlLimit** | **Number** | Maximum child token ttl allowed in uid-create-child-token. A struct tag cannot hold a constant, so dft must stay equal to types.UniversalIdentityDefaultTTLChildLimit | [optional] [default to 43200]
**deleteProtection** | **String** | Protection from accidental deletion of this object [true/false] | [optional] 
**denyInheritance** | **Boolean** | Deny from root to create children | [optional] 
**denyRotate** | **Boolean** | Deny from the token to rotate | [optional] 
**description** | **String** | Auth Method description | [optional] 
**expirationEventIn** | **[String]** | How many days before the expiration of the auth method would you like to be notified. | [optional] 
**forceSubClaims** | **Boolean** | if true: enforce role-association must include sub claims | [optional] 
**gwBoundIps** | **[String]** | A CIDR whitelist with the GW IPs that the access is restricted to | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**jwtTtl** | **Number** | Jwt TTL | [optional] [default to 0]
**name** | **String** | Auth Method name | 
**newName** | **String** | Auth Method new name | [optional] 
**owner** | **String** | Auth Method owner (free text, up to 255 characters). On update, omit to keep the current owner and pass an empty value to clear it | [optional] 
**productType** | **[String]** | Choose the relevant product type for the auth method [sm, sra, pm, dp, ca, ara] | [optional] 
**rmTag** | **[String]** | List of the existing tags that will be removed from this object | [optional] 
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**treeLength** | **Number** | Maximum UID tree depth allowed (child of child of ...) | [optional] [default to 200]
**ttl** | **Number** | Token ttl | [optional] [default to 60]
**uidExpirationEventAt** | **[String]** | Notify when this percent of the token TTL has elapsed (1-99). | [optional] 
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 


