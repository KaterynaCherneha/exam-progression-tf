terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "eu-central-1"
}

variable "docker_image" {
  type        = string
  description = "Docker image name with tag on DockerHub"
}

resource "aws_lightsail_container_service" "exam_service" {
  name  = "exam-progression-service"
  power = "nano"
  scale = 1
}

resource "aws_lightsail_container_service_deployment_version" "exam_deploy" {
  service_name = aws_lightsail_container_service.exam_service.name

  container {
    container_name = "progression-app"
    image          = var.docker_image
    ports = {
      "8001" = "HTTP"
    }
  }

  public_endpoint {
    container_name = "progression-app"
    container_port = 8001

    health_check {
      healthy_threshold   = 2
      unhealthy_threshold = 2
      timeout_seconds     = 2
      interval_seconds     = 5
      path                = "/health"
      success_codes       = "200-499"
    }
  }
}

output "app_url" {
  value = aws_lightsail_container_service.exam_service.url
}