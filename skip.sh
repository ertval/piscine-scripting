#!/usr/bin/env bash

set -euo pipefail

ls -l | sed -n 'n;p'
