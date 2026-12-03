
# Linux Fundamentals

## 1. What Is Linux?

Linux is an open-source operating system kernel used by distributions such as Ubuntu, Debian, Fedora, and Red Hat Enterprise Linux.

Linux is widely used in cloud infrastructure, servers, containers, and DevOps environments.

## 2. Linux Filesystem

Linux organizes files and directories in a hierarchical filesystem beginning at the root directory `/`.

Important directories:

- `/etc`: system-wide configuration files.
- `/home`: user home directories.
- `/var`: variable data such as logs and application data.
- `/tmp`: temporary files.
- `/usr`: user applications, libraries, and utilities.
- `/bin`: essential user commands on systems using this directory layout.
- `/opt`: optional application software.
- `/dev`: device files.
- `/proc`: virtual filesystem exposing process and kernel information.

## 3. File and Directory Commands

Common commands:

- `pwd`: displays the current working directory.
- `ls`: lists directory contents.
- `cd`: changes the current directory.
- `mkdir`: creates a directory.
- `touch`: creates an empty file or updates its timestamp.
- `cp`: copies files or directories.
- `mv`: moves or renames files.
- `rm`: removes files or directories.
- `find`: searches for files and directories.
- `cat`: displays file contents.

## 4. File Permissions

Linux permissions determine who can read, write, or execute a file.

Three permission categories:

- Owner: the file's owning user.
- Group: users belonging to the file's group.
- Others: all remaining users.

Permission types:

- `r`: read.
- `w`: write.
- `x`: execute.

Common commands:

- `chmod`: changes file permissions.
- `chown`: changes file ownership.
- `chgrp`: changes group ownership.

Example:

`chmod 755 deploy.sh`

This gives the owner read, write, and execute permissions, while group members and others receive read and execute permissions.

## 5. Process Management

A process is a running instance of a program.

Useful commands:

- `ps aux`: displays running processes.
- `top`: provides a live process overview.
- `kill`: sends a signal to a process.
- `kill -9`: sends SIGKILL to force termination.
- `jobs`: lists jobs in the current shell.
- `bg`: resumes a job in the background.
- `fg`: brings a job to the foreground.

SIGTERM should generally be preferred over SIGKILL when a process needs an opportunity to shut down gracefully.

## 6. Package Management

Linux distributions use package managers to install, update, and remove software.

Examples:

- Ubuntu and Debian: `apt`.
- Fedora: `dnf`.
- Arch Linux: `pacman`.

Common Debian-based commands:

- `sudo apt update`: refreshes package metadata.
- `sudo apt upgrade`: upgrades installed packages.
- `sudo apt install nginx`: installs Nginx.
- `sudo apt remove nginx`: removes a package.

## 7. Services and systemd

systemd is an init system and service manager used by many Linux distributions.

Common commands:

- `systemctl status nginx`: checks service status.
- `systemctl start nginx`: starts a service.
- `systemctl stop nginx`: stops a service.
- `systemctl restart nginx`: restarts a service.
- `systemctl enable nginx`: enables a service at boot.
- `systemctl disable nginx`: disables automatic startup.

## 8. Logs

Linux services and applications produce logs that help diagnose problems.

Common commands:

- `journalctl`: reads systemd journal logs.
- `journalctl -u nginx`: displays logs for a service.
- `tail -f /var/log/syslog`: follows a log file where that file exists.
- `grep "error" application.log`: searches for matching text.

## 9. SSH

Secure Shell (SSH) provides encrypted remote access to systems.

Example:

`ssh user@server-address`

SSH key authentication uses a public and private key pair.

The public key is placed on the remote system, while the private key must remain protected by its owner.

## Sources

- https://www.kernel.org/doc/
- https://ubuntu.com/server/docs
- https://www.gnu.org/software/coreutils/manual/
- https://man7.org/linux/man-pages/
- https://www.freedesktop.org/software/systemd/man/latest/

Document type: Curated technical notes
Topic: Linux fundamentals
