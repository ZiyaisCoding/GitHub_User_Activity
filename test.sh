#!/bin/bash

echo "===== GITHUB USER ACTIVITY CLI TESTS ====="

echo -e "\n===== NO USERNAME ====="
python3 app.py

echo -e "\n===== EMPTY USERNAME ====="
python3 app.py ""

echo -e "\n===== WHITESPACE USERNAME ====="
python3 app.py "   "

echo -e "\n===== VALID USER ====="
python3 app.py ZiyaisCoding

echo -e "\n===== INVALID USER ====="
python3 app.py this-user-should-not-exist-928374928374

echo -e "\n===== SPECIAL CHARACTERS ====="
python3 app.py "@@@"

echo -e "\n===== MULTIPLE ARGUMENTS ====="
python3 app.py ZiyaisCoding extra

echo -e "\n===== CASE VARIATION ====="
python3 app.py ziyaiscoding

echo -e "\n===== TESTS COMPLETED ====="