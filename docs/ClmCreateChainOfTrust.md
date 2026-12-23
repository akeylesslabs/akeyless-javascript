# akeyless.ClmCreateChainOfTrust

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alg** | **String** |  | [optional] 
**allowedDomains** | **String** | A list of the allowed domains that clients can request to be included in the certificate (in a comma-delimited list) | [optional] 
**autoRenew** | **Boolean** | Automatically renew certificates of the intermediate issuer before expiration | [optional] 
**basicConstraints** | **String** | The X.509 Basic Constraints of the root CA certificate. Format: [critical,]CA:true[,pathlen:N]. pathlen sets --max-path-len | [optional] 
**commonNameIntermediate** | **String** |  | [optional] [default to &#39;&lt;chain name&gt; Intermediate CA)&#39;]
**commonNameRoot** | **String** |  | [optional] [default to &#39;&lt;chain name&gt; Root CA)&#39;]
**createPrivateOcsp** | **Boolean** | Set this to enable an OCSP endpoint in the Gateway for both issuers | [optional] 
**createPublicCrl** | **Boolean** | Set this to allow both issuers to expose a public CRL endpoint | [optional] 
**deleteProtection** | **String** | Protection from accidental deletion of this object [true/false] | [optional] 
**enableAcme** | **Boolean** | If set, the intermediate issuer will support the acme protocol | [optional] 
**expirationEventIn** | **[String]** | How many days before the expiration of a certificate would you like to be notified (intermediate issuer) | [optional] 
**extendedKeyUsage** | **String** | A comma separated list of extended key usage for the intermediate (server-auth / client-auth / code-signing) | [optional] [default to &#39;server-auth,client-auth&#39;]
**gwClusterUrl** | **String** | The GW cluster URL of both issuers. Required to allow CRLs, OCSP, ACME or auto renewal | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**keyType** | **String** |  | [optional] 
**maxPathLen** | **Number** | The maximum number of intermediate certificates that can appear in a certification path | [optional] [default to 1]
**pkiChainName** | **String** | PKI chain name | 
**protectionKeyName** | **String** | The name of a key that used to encrypt the secrets values (if empty, the account default protectionKey key will be used) | [optional] 
**splitLevel** | **Number** | The number of fragments that the item will be split into | [optional] [default to 3]
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**ttlIntermediate** | **String** | The maximum requested Time To Live for issued certificate by default in seconds, supported formats are s,m,h,d | [optional] 
**ttlRoot** | **String** |  | [optional] [default to &#39;--ttl)&#39;]
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 


