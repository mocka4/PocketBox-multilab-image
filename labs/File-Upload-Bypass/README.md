# File Upload Bypass

## Objective
Bypass file upload restrictions to retrieve the flag.

## Start the Lab

pocketbox build
pocketbox run -p 8082:5000

Visit:
http://localhost:8082

## Goal
The app only allows image uploads.
Find a way to trick the system into accepting a "special" file.