# akeyless.CertificateInfo

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**extKeyUsage** | **[Number]** |  | [optional] 
**keyUsage** | **Number** | KeyUsage represents the set of actions that are valid for a given key. It&#39;s a bitmap of the KeyUsage* constants. | [optional] 
**certificatePem** | **String** | CertificatePem is the certificate itself as PEM. It is kept only for certificates imported from a pfx/p12 file, whose stored value is the password-protected file: the PEM is what lets such an item be re-encoded to pfx/jks or provisioned later, without the file&#39;s password. Empty otherwise. | [optional] 
**crlDistributionPoints** | **[String]** |  | [optional] 
**dnsNames** | **[String]** |  | [optional] 
**emailAddresses** | **[String]** |  | [optional] 
**extensions** | [**[Extension]**](Extension.md) |  | [optional] 
**ipAddresses** | **[String]** |  | [optional] 
**isCa** | **Boolean** |  | [optional] 
**issuer** | [**Name**](Name.md) |  | [optional] 
**issuingCertificateUrl** | **[String]** |  | [optional] 
**keySize** | **Number** |  | [optional] 
**notAfter** | **Date** |  | [optional] 
**notBefore** | **Date** |  | [optional] 
**ocspServer** | **[String]** |  | [optional] 
**publicKeyAlgorithmName** | **String** |  | [optional] 
**serialNumber** | **String** |  | [optional] 
**sha1Fingerprint** | **String** |  | [optional] 
**sha256Fingerprint** | **String** |  | [optional] 
**signature** | **String** |  | [optional] 
**signatureAlgorithmName** | **String** |  | [optional] 
**subject** | [**Name**](Name.md) |  | [optional] 
**subjectPublicKey** | **String** |  | [optional] 
**uris** | **[String]** |  | [optional] 
**version** | **Number** |  | [optional] 


