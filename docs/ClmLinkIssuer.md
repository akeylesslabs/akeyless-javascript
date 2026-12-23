# akeyless.ClmLinkIssuer

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**child** | **String** | The issuer that becomes the child | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**parent** | **String** | The issuer that becomes the parent | [optional] 
**reSign** | **Boolean** | Re-sign the child&#39;s CA certificate with the parent | [optional] [default to true]
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 


