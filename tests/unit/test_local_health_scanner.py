"""Regression tests for local_health_scanner.py fixes"""
import ast
import tempfile
from pathlib import Path
import pytest

# Import the module to test
import sys
sys.path.insert(0, str(Path(__file__).parents[2] / "hypercode" / "src" / "utils"))
from local_health_scanner import ProjectScanner, PROJECT_ROOT, SRC_DIR, DOCS_DIR, TEST_DIR


class TestProjectRoot:
    """Test that PROJECT_ROOT is correctly set to hypercode directory"""
    
    def test_project_root_is_hypercode(self):
        """PROJECT_ROOT should point to hypercode/, not hypercode/src/utils/"""
        assert PROJECT_ROOT.name == "hypercode"
        assert (PROJECT_ROOT / "src").exists()
        assert (PROJECT_ROOT / "docs").exists()
        assert (PROJECT_ROOT / "tests").exists()
    
    def test_src_dir_exists(self):
        """SRC_DIR should exist and be a subdirectory of PROJECT_ROOT"""
        assert SRC_DIR.exists()
        assert SRC_DIR.parent == PROJECT_ROOT
    
    def test_docs_dir_exists(self):
        """DOCS_DIR should exist and be a subdirectory of PROJECT_ROOT"""
        assert DOCS_DIR.exists()
        assert DOCS_DIR.parent == PROJECT_ROOT
    
    def test_tests_dir_exists(self):
        """TEST_DIR should exist and be a subdirectory of PROJECT_ROOT"""
        assert TEST_DIR.exists()
        assert TEST_DIR.parent == PROJECT_ROOT


class TestDocstringCoverage:
    """Test that docstring coverage is calculated correctly"""
    
    def test_docstring_coverage_50_percent(self):
        """1 of 2 documented items should report 50%, not 0%"""
        scanner = ProjectScanner()
        
        # Create test AST with 2 functions: 1 with docstring, 1 without
        code = '''
def documented_function():
    """This function has a docstring"""
    pass

def undocumented_function():
    pass
'''
        tree = ast.parse(code)
        scanner._analyze_ast(tree)
        scanner._calculate_metrics()
        
        # Should be 50% (1 documented out of 2 total)
        assert scanner.metrics["function_count"] == 2
        assert scanner.metrics["docstring_coverage"] == 50.0
    
    def test_docstring_coverage_100_percent(self):
        """All documented items should report 100%"""
        scanner = ProjectScanner()
        
        code = '''
def func1():
    """Docstring 1"""
    pass

def func2():
    """Docstring 2"""
    pass

class MyClass:
    """Class docstring"""
    pass
'''
        tree = ast.parse(code)
        scanner._analyze_ast(tree)
        scanner._calculate_metrics()
        
        # Should be 100% (3 documented out of 3 total)
        assert scanner.metrics["function_count"] == 2
        assert scanner.metrics["class_count"] == 1
        assert scanner.metrics["docstring_coverage"] == 100.0
    
    def test_docstring_coverage_0_percent(self):
        """No documented items should report 0%"""
        scanner = ProjectScanner()
        
        code = '''
def func1():
    pass

def func2():
    pass
'''
        tree = ast.parse(code)
        scanner._analyze_ast(tree)
        scanner._calculate_metrics()
        
        # Should be 0% (0 documented out of 2 total)
        assert scanner.metrics["function_count"] == 2
        assert scanner.metrics["docstring_coverage"] == 0.0
    
    def test_docstring_coverage_no_items(self):
        """No items should report 0% coverage"""
        scanner = ProjectScanner()
        scanner._calculate_metrics()
        
        assert scanner.metrics["docstring_coverage"] == 0


class TestAsyncFunctionDef:
    """Test that async functions are counted"""
    
    def test_async_function_counted(self):
        """AsyncFunctionDef should be counted in function_count"""
        scanner = ProjectScanner()
        
        code = '''
async def async_func():
    """Async function with docstring"""
    pass

def sync_func():
    """Sync function with docstring"""
    pass
'''
        tree = ast.parse(code)
        scanner._analyze_ast(tree)
        
        # Both async and sync functions should be counted
        assert scanner.metrics["function_count"] == 2
    
    def test_async_function_docstring_coverage(self):
        """Async functions should contribute to docstring coverage"""
        scanner = ProjectScanner()
        
        code = '''
async def documented_async():
    """Has docstring"""
    pass

async def undocumented_async():
    pass

def documented_sync():
    """Has docstring"""
    pass
'''
        tree = ast.parse(code)
        scanner._analyze_ast(tree)
        scanner._calculate_metrics()
        
        # 3 functions total, 2 documented = 66.67%
        assert scanner.metrics["function_count"] == 3
        assert scanner.metrics["docstring_coverage"] == pytest.approx(66.67, rel=0.01)


class TestDirectoryHandling:
    """Test that missing directories are handled correctly"""
    
    def test_missing_directory_error(self):
        """Missing directory should add error message"""
        scanner = ProjectScanner()
        
        # Try to scan a non-existent directory
        with tempfile.TemporaryDirectory() as tmpdir:
            fake_dir = Path(tmpdir) / "nonexistent"
            scanner._scan_directory(fake_dir)
        
        # Should have an error about missing directory
        assert len(scanner.metrics["errors"]) > 0
        assert "Directory not found" in scanner.metrics["errors"][0]
