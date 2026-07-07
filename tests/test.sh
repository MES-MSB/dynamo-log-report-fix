#!/bin/bash

set +e

pytest /tests/test_outputs.py -rA
STATUS=$?

mkdir -p /logs/verifier

if [ $STATUS -eq 0 ]; then
    echo "1" > /logs/verifier/reward.txt
else
    echo "0" > /logs/verifier/reward.txt
fi

exit 0