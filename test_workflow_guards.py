from orchestrator.workflow import SoftwareFactoryOrchestrator


def test_workflow_guards():
    factory = SoftwareFactoryOrchestrator()

    # Test 1: Debugging without a project
    try:
        factory.run_debugging()
    except RuntimeError:
        print("Test 1 passed: Debugging requires a project.")

    # Test 2: Applying fixes without a project
    try:
        factory.apply_fixes(approved=True)
    except RuntimeError:
        print("Test 2 passed: Fix application requires a project.")

    # Test 3: Static review without a project
    try:
        factory.run_static_review()
    except RuntimeError:
        print("Test 3 passed: Static review requires a project.")


if __name__ == "__main__":
    test_workflow_guards()
