import argparse
from bandit.core import manager as bandit_manager

def scan_code(path):
    """Run Bandit scan."""
    b_mgr = bandit_manager.BanditManager()
    b_mgr.discover_files([path], recursive=True)
    b_mgr.run_tests()
    results = b_mgr.get_issue_list()
    return results

def generate_report(results):
    """Print report with NIST suggestions."""
    for issue in results:
        print(f"Severity: {issue.severity} - {issue.test}: {issue.text}")
        # Example suggestion
        print("Remediation: Use secure practices (NIST SP 800-53: IA-5 for auth)")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Secure Code Checker")
    parser.add_argument("--path", required=True, help="Path to code directory/file")
    args = parser.parse_args()
    
    results = scan_code(args.path)
    generate_report(results)