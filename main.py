#!/bin/bash
# Terraform - Infrastructure as Code
# Common Terraform operations

DIR="${2:-.}"

usage() {
    cat << 'EOF'
Terraform - Infrastructure as Code
Usage: terraform <command> [dir]

Commands:
  init [dir]      Initialize Terraform
  plan [dir]      Create execution plan
  apply [dir]     Apply changes
  destroy [dir]   Destroy resources
  show [dir]      Show current state
  output [dir]    Show outputs
  validate [dir]  Validate config
  fmt [dir]      Format code

Examples:
  terraform init
  terraform plan /path/to/config
  terraform apply /path/to/config
  terraform destroy -auto-approve
EOF
}

cd "$DIR"

case "$1" in
    init)     terraform init ;;
    plan)     terraform plan ;;
    apply)    terraform apply ;;
    destroy)  terraform destroy ;;
    show)     terraform show ;;
    output)   terraform output ;;
    validate) terraform validate ;;
    fmt)      terraform fmt ;;
    *)        usage ;;
esac
