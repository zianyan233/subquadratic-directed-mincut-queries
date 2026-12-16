#!/bin/sh
set -eu
cd "$(dirname "$0")"
lake build DirectedGlobalCut
lake env lean -DwarningAsError=true Probe.lean
