output "resource_group_name" {
  description = "Name of the resource group"
  value       = azurerm_resource_group.rg.name
}

output "storage_account_name" {
  description = "Name of the storage account for static website"
  value       = azurerm_storage_account.storage.name
}

output "storage_primary_endpoint" {
  description = "Primary endpoint of the storage account"
  value       = azurerm_storage_account.storage.primary_blob_endpoint
}

output "function_app_name" {
  description = "Name of the function app"
  value       = azurerm_linux_function_app.func.name
}

output "function_app_hostname" {
  description = "Hostname of the function app"
  value       = azurerm_linux_function_app.func.default_site_hostname
}

output "cosmosdb_account_name" {
  description = "Name of the Cosmos DB account"
  value       = azurerm_cosmosdb_account.cdb.name
}

output "cosmosdb_database_name" {
  description = "Name of the Cosmos DB SQL database"
  value       = azurerm_cosmosdb_sql_database.db.name
}

output "cosmosdb_connection_string" {
  description = "Connection string for Cosmos DB account"
  value       = azurerm_cosmosdb_account.cdb.primary_connection_string
  sensitive   = true
}

output "application_insights_name" {
  description = "Name of the Application Insights resource"
  value       = azurerm_application_insights.ai.name
}

output "key_vault_name" {
  description = "Name of the Key Vault"
  value       = azurerm_key_vault.kv.name
}