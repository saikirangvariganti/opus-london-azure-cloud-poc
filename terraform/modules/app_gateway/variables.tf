variable "name" {
  description = "Name of the Application Gateway"
  type        = string
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "uksouth"
}

variable "resource_group_name" {
  description = "Resource group name"
  type        = string
}

variable "subnet_id" {
  description = "Subnet ID for Application Gateway"
  type        = string
}

variable "capacity" {
  description = "Capacity (instance count) of the Application Gateway"
  type        = number
  default     = 2
}

variable "common_tags" {
  description = "Common tags to apply"
  type        = map(string)
  default     = {}
}
