# akeyless.ClmKeyGenFlags

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**alg** | **String** | The algorithm to use for generating the new key | [optional] [default to &#39;RSA4096&#39;]
**certDataBase64** | **String** | The CA certificate to import (PEM), base64 encoded | [optional] 
**_import** | **Boolean** | Import a key and a certificate instead of generating them | [optional] 
**keyDataBase64** | **String** | The RSA private key to import (PEM or OpenSSH), base64 encoded | [optional] 
**keyType** | **String** | The type of the key to generate (dfc/classic-key) | [optional] [default to &#39;dfc&#39;]
**protectionKeyName** | **String** | The name of a key that is used to encrypt the secret values of a generated classic key | [optional] 
**splitLevel** | **Number** | The number of fragments that the DFC key will be split into | [optional] [default to 3]


