require 'yaml'

config_data = YAML.load_file('config.yaml')

Vagrant.configure("2") do |config|
    config.vm.box = "generic/rocky9"
    config.vm.host_name = config_data["vm_name"]
    config.ssh.insert_key = true
    
    config.vm.provider "virtualbox" do |vb|
        vb.name = "test-vm"
        vb.memory = config_data["vm_memory"]
        vb.cpus = config_data["vm_cpus"]
    end

    config.vm.provision "shell", inline: <<-SHELL
        echo 'root:#{config_data['root_password']}' | chpasswd
        
        sed -i 's/^#PermitRootLogin yes/PermitRootLogin yes/' /etc/ssh/sshd_config
        sed -i 's/^#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config
        systemctl restart sshd

        dnf config-manager --add-repo https://download.docker.com/linux/rhel/docker-ce.repo
        dnf install -y docker-ce docker-ce-cli containerd.io
        
        systemctl enable docker --now

        dnf install -y elinks
        
    SHELL

    config.vm.provision "ansible" do |ansible|
        ansible.playbook = "ansible/docker.yaml"
        ansible.extra_vars = {
            special_ansible_user: 'vagrant'
        }
        ansible.verbose = true
    end

end