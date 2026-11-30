
import streamlit as st
from orchestrator.workflow import SoftwareFactoryOrchestrator

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="DevFactoryAI",
    page_icon="🏭",
    layout="wide"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "software_idea" not in st.session_state:
    st.session_state.software_idea = ""

if "workflow_started" not in st.session_state:
    st.session_state.workflow_started = False

if "factory" not in st.session_state:
    st.session_state.factory = SoftwareFactoryOrchestrator()

if "workflow_result" not in st.session_state:
    st.session_state.workflow_result = None

if "workflow_error" not in st.session_state:
    st.session_state.workflow_error = None

if "files_saved" not in st.session_state:
    st.session_state.files_saved = False


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🏭 DevFactoryAI")
st.caption("Your AI-powered Agentic Software Development Factory")

st.divider()

# --------------------------------------------------
# INTRODUCTION
# --------------------------------------------------

st.subheader("Build software with AI agents")

st.write(
    """
    Transform your software ideas into structured projects.

    DevFactoryAI uses specialized AI agents to collaborate
    across different stages of the Software Development
    Life Cycle (SDLC).
    """
)

# --------------------------------------------------
# SOFTWARE IDEA INPUT
# --------------------------------------------------

st.subheader("Start a new project")

with st.form("project_form"):

    software_idea = st.text_area(
        "Describe the software you want to build",
        placeholder=(
            "Example: Build a student attendance "
            "management system with login, attendance "
            "tracking and reports."
        ),
        height=150
    )

    submitted = st.form_submit_button(
        "🚀 Start Building",
        use_container_width=True
    )

    if submitted:
        if not software_idea.strip():
            st.warning("Please describe your software idea.")

        else:
            st.session_state.software_idea = software_idea.strip()
            st.session_state.workflow_started = True
            st.session_state.files_saved = False
            st.session_state.workflow_error = None

            try:
                with st.spinner(
                    "DevFactoryAI is working on your project..."
                ):
                    result = st.session_state.factory.run_workflow(
                        software_idea=software_idea.strip()
                    )

                    st.session_state.workflow_result = result

            except Exception as error:
                st.session_state.workflow_error = str(error)
                st.session_state.workflow_result = None

# --------------------------------------------------
# DISPLAY SUBMITTED IDEA
# --------------------------------------------------

# --------------------------------------------------
# WORKFLOW RESULTS
# --------------------------------------------------

if st.session_state.workflow_error:
    st.error(
        f"Workflow failed: {st.session_state.workflow_error}"
    )

if st.session_state.workflow_result:

    result = st.session_state.workflow_result

    if result["status"] == "awaiting_approval":
        st.info(
            "Requirements, design and code generation completed. "
            "Awaiting your approval."
        )
    elif result["status"] == "saved":
        st.success("Project generated and saved successfully!")
    else:
        st.info(f"Project status: {result['status']}")

    st.subheader("Project Overview")

    st.write(
        f"Project ID: {result['project_id']}"
    )

    st.write(
        f"Status: {result['status']}"
    )

    # ----------------------------------------------
    # REQUIREMENTS AND DESIGN
    # ----------------------------------------------

    tab1, tab2, tab3 = st.tabs(
        ["Requirements", "Software Design", "Generated Code"]
    )

    with tab1:
        st.markdown("### Software Requirements Specification")
        st.markdown(result["requirements"])

    with tab2:
        st.markdown("### Software Design Document")
        st.markdown(result["design"])

    with tab3:
        st.markdown("### Generated Source Files")

        for file in result["implementation"]["files"]:

            with st.expander(file["path"]):
                st.code(
                    file["content"],
                    language="python"
                )

    # ----------------------------------------------
    # HUMAN APPROVAL
    # ----------------------------------------------

    st.divider()

    if result["status"] == "awaiting_approval":

        st.warning(
            "Review the generated files before approving "
            "project creation."
        )

        if st.button(
            "Approve and Save Project",
            type="primary",
            use_container_width=True
        ):

            try:
                with st.spinner("Saving generated files..."):

                    saved_result = (
                        st.session_state.factory.save_project(
                            approved=True
                        )
                    )

                    st.session_state.workflow_result = saved_result
                    st.session_state.files_saved = True

                st.success("Project files saved successfully!")
                st.rerun()

            except Exception as error:
                st.error(f"File creation failed: {error}")

   
    # ----------------------------------------------
    # TESTING, DEBUGGING AND FIXING
    # ----------------------------------------------

    if result["status"] == "saved":

        st.success("Project has been saved.")

        st.markdown("### Generated Files")

        for path in result["created_files"]:
            st.code(path)

        # ------------------------------------------
        # INITIAL TESTING / RETESTING
        # ------------------------------------------

        testing_status = result["testing_status"]

        if testing_status in ("not_started", "failed", "ready_for_rerun"):

            if testing_status == "ready_for_rerun":
                button_label = "Run Static Review Again"
                description = (
                    "Approved fixes have been applied. "
                    "Review the updated implementation."
                )
            else:
                button_label = "Run Static Code Review"
                description = (
                    "The Testing Agent will review your generated code."
                )

            st.markdown("### Testing Stage")
            st.info(description)

            if st.button(
                button_label,
                use_container_width=True
            ):

                try:
                    with st.spinner(
                        "Testing Agent is reviewing your code..."
                    ):

                        reviewed_result = (
                            st.session_state.factory.run_static_review()
                        )

                        st.session_state.workflow_result = reviewed_result

                    st.rerun()

                except Exception as error:
                    st.error(f"Static review failed: {error}")

        elif testing_status == "running":
            st.info("Static review is currently running.")

        # ------------------------------------------
        # TESTING REPORT
        # ------------------------------------------

        if result["testing_status"] == "completed":

            report = result["testing_report"]

            st.divider()
            st.subheader("🧪 Testing Agent Report")

            st.markdown("### Summary")
            st.write(report["summary"])

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Test Cases",
                    len(report["test_cases"])
                )

            with col2:
                st.metric(
                    "Potential Findings",
                    len(report["findings"])
                )

            st.markdown("### Test Cases")

            for case in report["test_cases"]:

                with st.expander(
                    f"{case['id']} — {case['description']}"
                ):
                    st.write("Requirement:", case["requirement_id"])
                    st.write("Type:", case["type"])
                    st.write("Expected:", case["expected_result"])

            st.markdown("### Potential Findings")

            if report["findings"]:

                for finding in report["findings"]:

                    with st.expander(
                        f"{finding['id']} — {finding['severity']} — "
                        f"{finding['category']}"
                    ):
                        st.write("Description:", finding["description"])
                        st.write("File:", finding["file_path"])
                        st.write("Evidence:", finding["evidence"])
                        st.write(
                            "Recommendation:",
                            finding["recommendation"]
                        )

            else:
                st.success("No potential findings were reported.")

            st.markdown("### Unverified Requirements")

            if report["unverified_requirements"]:

                for item in report["unverified_requirements"]:
                    st.write("- ", item)

            else:
                st.info("No unverified requirements were reported.")

            # --------------------------------------
            # DEBUGGING AGENT
            # --------------------------------------

            st.divider()
            st.subheader("🔧 Debugging Agent")

            debugging_status = result["debugging_status"]

            if debugging_status in ("not_started", "failed"):

                if report["findings"]:

                    st.write(
                        "The Debugging Agent can analyze the findings "
                        "and propose corrections."
                    )

                    if st.button(
                        "Analyze Findings with Debugging Agent",
                        use_container_width=True
                    ):

                        try:
                            with st.spinner(
                                "Debugging Agent is analyzing the issues..."
                            ):

                                debug_result = (
                                    st.session_state.factory.run_debugging()
                                )

                                st.session_state.workflow_result = debug_result

                            st.rerun()

                        except Exception as error:
                            st.error(f"Debugging failed: {error}")

                else:
                    st.success(
                        "No findings are available for debugging."
                    )

            elif debugging_status == "running":
                st.info("Debugging analysis is currently running.")

            elif debugging_status == "no_findings":
                st.success("No corrections are required.")

            # --------------------------------------
            # DISPLAY DEBUGGING REPORT
            # --------------------------------------

            debug_report = result["debugging_report"]

            if debug_report:

                st.markdown("### Debugging Report")

                st.write(debug_report["summary"])

                fixes = debug_report.get("fixes", [])

                st.write("Proposed fixes:", len(fixes))

                for index, fix in enumerate(fixes, start=1):

                    with st.expander(
                        f"Fix {index} — {fix['file_path']}"
                    ):

                        st.write("Issue:", fix["issue"])
                        st.write("Explanation:", fix["explanation"])
                        st.write(
                            "Related findings:",
                            ", ".join(fix["finding_ids"])
                        )

                        st.markdown("#### Proposed corrected code")

                        st.code(
                            fix["corrected_content"],
                            language="text"
                        )

            # --------------------------------------
            # HUMAN APPROVAL FOR FIXES
            # --------------------------------------

            if result["fix_status"] == "awaiting_approval":

                st.divider()

                st.warning(
                    "Review the proposed corrections carefully. "
                    "The generated project will only be modified "
                    "after your approval."
                )

                if st.button(
                    "Approve and Apply Fixes",
                    type="primary",
                    use_container_width=True
                ):

                    try:
                        with st.spinner(
                            "Applying approved corrections..."
                        ):

                            updated_result = (
                                st.session_state.factory.apply_fixes(
                                    approved=True
                                )
                            )

                            st.session_state.workflow_result = updated_result

                        st.success("Approved corrections applied!")
                        st.rerun()

                    except Exception as error:
                        st.error(f"Fix application failed: {error}")

            # --------------------------------------
            # RE-TESTING STATUS
            # --------------------------------------

            if result["fix_status"] == "applied":

                st.success(
                    "Corrections applied successfully. "
                    "Run another static review to evaluate the changes."
                )

            # --------------------------------------
            # TEST REPORT COMPARISON
            # --------------------------------------

            if result["testing_history"]:

                st.divider()
                st.subheader("📊 Testing History")

                previous_report = result["testing_history"][-1]
                current_report = result["testing_report"]

                old_count = len(previous_report["findings"])
                new_count = len(current_report["findings"])

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Previous Findings",
                        old_count
                    )

                with col2:
                    st.metric(
                        "Current Findings",
                        new_count
                    )

                with col3:
                    st.metric(
                        "Change in Findings",
                        new_count - old_count,
                        delta_color="inverse"
                    )

                with st.expander("View Previous Testing Report"):
                    st.write(previous_report["summary"])

                    for finding in previous_report["findings"]:
                        st.write(
                            f"- {finding['id']}: "
                            f"{finding['description']}"
                        )

# --------------------------------------------------
# SDLC AGENT OVERVIEW
# --------------------------------------------------

st.divider()

st.subheader("Your AI development team")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📋 Requirements Agent")
    st.write("Analyses your idea and prepares software requirements.")

    st.markdown("### 🏗️ Design Agent")
    st.write("Creates software architecture and design.")

    st.markdown("### 💻 Developer Agent")
    st.write("Generates source code based on the software design.")

with col2:
    st.markdown("### 🧪 Testing Agent")
    st.write("Reviews generated code and identifies potential issues.")

    st.markdown("### 🔧 Debugging Agent")
    st.write("Analyzes testing findings and proposes code corrections.")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "DevFactoryAI | Multi-Agent Software Development System"
)
