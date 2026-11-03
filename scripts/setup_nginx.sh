#!/bin/bash
#Installs and starts Nginx if not already installed. Logs to logs/provisioning.log

LOG_FILE="logs/provisioning.log"
mkdir -p "$(dirname "$LOG_FILE")"

log() {
    local level="$1"; shift
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $level - $*" | tee -a "$LOG_FILE"
}

log INFO "Nginx setup started"

log INFO "Checking if nginx is already installed"
if dpkg -s nginx &> /dev/null 
then
     log INFO "Nginx already installed, skipping installation"

else
    log INFO "Nginx not installed, starting installation"
    log INFO "Updating packages"
    if ! sudo apt-get update -qq #update packages to get the latest versions
    then
        log ERROR "apt-get update failed"
        exit 1
    fi

    if ! sudo apt-get install -y -qq nginx #install nginx
    then
        log ERROR "Nginx installation failed"
        exit 1
    fi

    log INFO "Nginx installed successfully"
fi
log INFO "Starting Nginx"
if ! sudo service nginx start #starts nginx service
then
    log ERROR "Failed to start Nginx"
    exit 1
fi

log INFO "Nginx setup is finished and running"
exit 0