#!/bin/bash
STAMP=$(date +"%Y%m%d_%H%M%S")
cp app/logs/app.log log_archive/app_$STAMP.log
