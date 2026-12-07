terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = var.region
  shared_credentials_files = ["/mnt/c/Users/lucho/.aws/credentials"]
  profile = "sa_admin"
}