# Command Injection 101

## Objective
Exploit the ping tool to execute system commands and retrieve the flag.

## Start the Lab

pocketbox build
pocketbox run -p 8081:5000

Visit:
http://localhost:8081

## Goal
The input is used directly in a system command.
Find a way to inject another command.

If successful, you will reveal a flag.