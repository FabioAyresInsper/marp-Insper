FROM mcr.microsoft.com/devcontainers/base:ubuntu-24.04

RUN apt update -y && apt upgrade -y

RUN apt install -y \
    python3-pip \
    python3-venv \
    git \
    curl \
    wget \
    npm \
    build-essential

RUN apt autoremove -y && apt autoclean -y

RUN npm install -g @marp-team/marp-cli

USER vscode
WORKDIR /home/vscode
