# akeyless.ClmImportCertificate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**certDataBase64** | **String** | Content of the certificate in a Base64 format. | [optional] 
**deleteProtection** | **String** | Protection from accidental deletion of this object [true/false] | [optional] 
**description** | **String** | Description of the object | [optional] 
**expirationEventIn** | **[String]** | How many days before the expiration of the certificate would you like to be notified. | [optional] 
**format** | **String** | Format of the certificate and private key, possible values: cer,crt,pem,pfx,p12. Required when passing inline certificate content with --cert-data-base64 or --key-data-base64, otherwise format is derived from the file extension. | [optional] [default to &#39;pem&#39;]
**itemCustomFields** | **{String: String}** | Additional custom fields to associate with the item | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**key** | **String** | The name of a key to use to encrypt the certificate&#39;s key (if empty, the account default protectionKey key will be used) | [optional] 
**keyDataBase64** | **String** | Content of the certificate&#39;s private key in a Base64 format. | [optional] 
**metadata** | **String** | Deprecated - use description | [optional] 
**name** | **String** | Certificate name | 
**tag** | **[String]** | Add tags attached to this object | [optional] 
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 


