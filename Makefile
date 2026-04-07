.PHONY: bootstrap simple docker auto_script

bootstrap:
	ansible-playbook -i ./ansible/settings/inventory.ini ./ansible/first_start.yaml --ask-pass

simple:
	ansible-playbook -i ./ansible/settings/inventory.ini ./ansible/playbook.yaml

docker:
	ansible-playbook -i ./ansible/settings/inventory.ini ./ansible/docker.yaml

auto_script:
	./scripts/setup_env.sh
	vagrant up --provider=virtualbox