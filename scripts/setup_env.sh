#!/bin/bash

set -e
if ! command -v vagrant &> /dev/null; then
    wget -q -O- https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg
    echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list > /dev/null

    sudo apt update
    sudo apt install -y vagrant 
fi

if (grep -qi microsoft /proc/version 2>/dev/null || grep -qi wsl /proc/version 2>/dev/null) && \
    ! vagrant plugin list | grep -q "virtualbox_WSL2"; then
    vagrant plugin install virtualbox_WSL2
fi

echo "Environment was setup. Vagrant: $(vagrant --version)"