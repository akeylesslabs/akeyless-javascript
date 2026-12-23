# akeyless.ClmGetIssuer

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accessibility** | **String** | for personal password manager | [optional] [default to &#39;regular&#39;]
**bastionDetails** | **Boolean** | Indicate if the issuer should return with ztb cluster details (url, etc) | [optional] [default to false]
**derCertificateFormat** | **Boolean** | The certificate will be displayed in DER format | [optional] [default to false]
**displayId** | **String** | The display id of the issuer | [optional] 
**gatewayDetails** | **Boolean** | Indicate if the issuer should return with clusters details (url, etc) | [optional] [default to false]
**includeChain** | **Boolean** | Add the certificate chain of the issuer (its parent issuers) to the output | [optional] [default to false]
**itemCustomFieldsDetails** | **Boolean** | Include all item custom fields details | [optional] [default to false]
**itemId** | **Number** | Item id of the issuer | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**name** | **String** | Issuer name | [optional] 
**outputFormat** | **String** | The format of the issuer certificate: pem or der | [optional] [default to &#39;pem&#39;]
**servicesDetails** | **Boolean** | Include all associated services details | [optional] [default to false]
**showEndpoints** | **Boolean** | Print the CRL, OCSP and ACME directory URLs of the issuer | [optional] [default to false]
**showVersions** | **Boolean** | Include all issuer versions in reply | [optional] [default to false]
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 


