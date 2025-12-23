#!/bin/bash
# 项目验证脚本
# Project Validation Script

echo "=================================="
echo "Power Generation AI Agents"
echo "Project Structure Validation"
echo "=================================="
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Counter
PASSED=0
FAILED=0

# Function to check
check() {
    if [ $1 -eq 0 ]; then
        echo -e "${GREEN}✓${NC} $2"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} $2"
        ((FAILED++))
    fi
}

echo "1. Checking Directory Structure..."
echo "----------------------------------"

[ -d "agents" ]; check $? "agents/ directory exists"
[ -d "core" ]; check $? "core/ directory exists"
[ -d "examples" ]; check $? "examples/ directory exists"
[ -d "knowledge" ]; check $? "knowledge/ directory exists"
[ -d "docs" ]; check $? "docs/ directory exists"

echo ""
echo "2. Checking Core Files..."
echo "----------------------------------"

[ -f "README.md" ]; check $? "README.md exists"
[ -f "LICENSE" ]; check $? "LICENSE exists"
[ -f "requirements.txt" ]; check $? "requirements.txt exists"
[ -f ".gitignore" ]; check $? ".gitignore exists"
[ -f ".env.example" ]; check $? ".env.example exists"
[ -f "CONTRIBUTING.md" ]; check $? "CONTRIBUTING.md exists"
[ -f "CHANGELOG.md" ]; check $? "CHANGELOG.md exists"

echo ""
echo "3. Checking Core Modules..."
echo "----------------------------------"

[ -f "core/__init__.py" ]; check $? "core/__init__.py exists"
[ -f "core/config.py" ]; check $? "core/config.py exists"
[ -f "core/llm_client.py" ]; check $? "core/llm_client.py exists"
[ -f "core/knowledge_base.py" ]; check $? "core/knowledge_base.py exists"

echo ""
echo "4. Checking Agents..."
echo "----------------------------------"

[ -f "agents/__init__.py" ]; check $? "agents/__init__.py exists"
[ -f "agents/base_agent.py" ]; check $? "agents/base_agent.py exists"
[ -f "agents/fault_diagnosis_agent.py" ]; check $? "agents/fault_diagnosis_agent.py exists"

echo ""
echo "5. Checking Examples..."
echo "----------------------------------"

[ -f "examples/__init__.py" ]; check $? "examples/__init__.py exists"
[ -f "examples/gradio_demo.py" ]; check $? "examples/gradio_demo.py exists"
[ -f "examples/cli_demo.py" ]; check $? "examples/cli_demo.py exists"
[ -f "examples/simple_example.py" ]; check $? "examples/simple_example.py exists"

echo ""
echo "6. Checking Knowledge Base..."
echo "----------------------------------"

[ -f "knowledge/README.md" ]; check $? "knowledge/README.md exists"
[ -f "knowledge/fault_cases.md" ]; check $? "knowledge/fault_cases.md exists"
[ -f "knowledge/maintenance_guide.md" ]; check $? "knowledge/maintenance_guide.md exists"

echo ""
echo "7. Checking Documentation..."
echo "----------------------------------"

[ -f "docs/FAQ.md" ]; check $? "docs/FAQ.md exists"
[ -f "docs/tutorial.md" ]; check $? "docs/tutorial.md exists"

echo ""
echo "8. Python Syntax Check..."
echo "----------------------------------"

if command -v python3 &> /dev/null; then
    python3 -m py_compile core/*.py 2>/dev/null
    check $? "core/ modules syntax valid"
    
    python3 -m py_compile agents/*.py 2>/dev/null
    check $? "agents/ modules syntax valid"
    
    python3 -m py_compile examples/*.py 2>/dev/null
    check $? "examples/ scripts syntax valid"
else
    echo -e "${YELLOW}⚠${NC} Python3 not found, skipping syntax check"
fi

echo ""
echo "=================================="
echo "Validation Summary"
echo "=================================="
echo -e "${GREEN}Passed: $PASSED${NC}"
echo -e "${RED}Failed: $FAILED${NC}"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✓ All checks passed!${NC}"
    exit 0
else
    echo -e "${RED}✗ Some checks failed!${NC}"
    exit 1
fi
