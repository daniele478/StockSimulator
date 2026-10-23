resource "azurerm_application_insights" "ai" {
  name                = "${var.project_name}-ai-${random_id.suffix.hex}"
  location            = azurerm_resource_group.rg.location
  resource_group_name = azurerm_resource_group.rg.name
  application_type    = "web"

  tags = var.tags
}