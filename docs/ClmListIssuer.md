# akeyless.ClmListIssuer

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**accessibility** | **String** | for personal password manager | [optional] [default to &#39;regular&#39;]
**advancedFilter** | **String** | Filter by item name/username/website or part of it | [optional] 
**autoPagination** | **String** | Retrieve all items using pagination, when disabled retrieving only first 1000 items | [optional] [default to &#39;enabled&#39;]
**currentFolder** | **Boolean** | List only items in the current folder (excludes subfolders) | [optional] [default to false]
**filter** | **String** | Filter by item name or part of it | [optional] 
**json** | **Boolean** | Set output format to JSON | [optional] [default to false]
**minimalView** | **Boolean** | Show only basic information of the items | [optional] 
**modifiedAfter** | **Number** | List only items modified after specified date (in unix time) | [optional] 
**paginationToken** | **String** | Next page reference | [optional] 
**path** | **String** | Path to folder | [optional] 
**tag** | **String** | Filter by item tag | [optional] 
**token** | **String** | Authentication token (see &#x60;/auth&#x60; and &#x60;/configure&#x60;) | [optional] 
**uidToken** | **String** | The universal identity token, Required only for universal_identity authentication | [optional] 
**filterCaLevel** | **String** | Keep only the issuers of this ca-level: root, intermediate, external or all | [optional] 


