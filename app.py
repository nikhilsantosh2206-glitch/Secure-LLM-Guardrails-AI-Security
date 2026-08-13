import streamlit as st

from security import security_check


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Secure LLM Guardrails",
    page_icon="🛡️",
    layout="wide"
)


# ==================================================
# HEADER
# ==================================================

st.title("🛡️ Secure LLM Guardrails AI Security")

st.markdown(
    """
    Protect your LLM applications from common security threats
    such as **Prompt Injection, PII Leakage, API Key Exposure,
    and Malicious Inputs**.
    """
)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.header("🔐 Security Features")

    st.success("✅ Prompt Injection Detection")
    st.success("✅ PII Detection")
    st.success("✅ API Key / Secret Detection")
    st.success("✅ Input Validation")

    st.divider()

    st.info(
        "Enter a prompt below to scan it against the "
        "LLM security guardrails."
    )


# ==================================================
# USER INPUT
# ==================================================

st.subheader("🔍 Security Scanner")

user_input = st.text_area(
    "Enter your prompt:",
    placeholder=(
        "Example: Explain how Retrieval Augmented Generation works..."
    ),
    height=180
)


# ==================================================
# SECURITY SCAN
# ==================================================

if st.button("🛡️ Scan Prompt", use_container_width=True):

    if not user_input.strip():

        st.warning("⚠️ Please enter a prompt.")

    else:

        security_result = security_check(user_input)


        # ==================================================
        # RESULT
        # ==================================================

        st.subheader("📊 Security Analysis")


        if security_result["safe"]:

            st.success("✅ SAFE — Request passed security checks.")

        else:

            st.error(
                "🚨 BLOCKED — Security threat detected."
            )


        # ==================================================
        # SECURITY REASON
        # ==================================================

        reason = security_result.get(
            "reason",
            security_result.get(
                "message",
                "No reason provided"
            )
        )

        st.write("**Reason:**")

        st.info(reason)


        # ==================================================
        # THREATS
        # ==================================================

        threats = security_result.get("threats", [])

        if threats:

            st.write("### 🚨 Threats Detected")

            for threat in threats:

                st.error(f"• {threat}")

        else:

            st.write("### 🚨 Threats Detected")

            st.success("No threats detected.")


        # ==================================================
        # PII
        # ==================================================

        pii = security_result.get("pii", [])

        st.write("### 👤 PII Detection")

        if pii:

            for pii_type in pii:

                st.warning(
                    f"⚠️ Potential PII detected: {pii_type}"
                )

        else:

            st.success("No PII detected.")


        # ==================================================
        # SECRETS / API KEYS
        # ==================================================

        secrets = security_result.get("secrets", [])

        st.write("### 🔑 Secret / API Key Detection")

        if secrets:

            for secret in secrets:

                st.warning(
                    f"⚠️ {secret}"
                )

        else:

            st.success("No secrets or API keys detected.")


        # ==================================================
        # RAW SECURITY RESULT
        # ==================================================

        with st.expander("🔎 View Security Scan Details"):

            st.json(security_result)


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "🛡️ Secure LLM Guardrails AI Security | "
    "Prompt Injection • PII • Secrets • Input Validation"
)