resource "azurerm_resource_group" "rg" {
  name     = "${var.project_name}-rg-${random_id.suffix.hex}"
  location = var.region
  tags     = var.tags
}