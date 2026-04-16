variable "aws_region" {
  description = "AWS region for resources"
  type        = string
}

variable "openrouter_api_key" {
  description = "OpenRouter API key for the researcher agent (https://openrouter.ai/keys)"
  type        = string
  sensitive   = true
}

variable "alex_api_endpoint" {
  description = "Alex API endpoint from Part 3"
  type        = string
}

variable "alex_api_key" {
  description = "Alex API key from Part 3"
  type        = string
  sensitive   = true
}

variable "scheduler_enabled" {
  description = "Enable automated research scheduler"
  type        = bool
  default     = false
}
