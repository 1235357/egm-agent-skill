# Optional host hook: boundary and future work

**No active hook adapter ships in this draft.** There is no hook configuration, shell wrapper installation, or claim that the host automatically intercepts agent actions. The core gate is invoked explicitly.

Official references for a future integration:
- [ChatGPT hooks documentation](https://learn.chatgpt.com/docs/hooks)
- [OpenAI plugin building documentation](https://developers.openai.com/plugins/build/plugins)

Read the current host documentation before designing an adapter. Installation, manual trust/enablement, and an observed invocation are separate steps. Files in a repository do not establish that any of them occurred.

A future adapter would need a reviewed mapping from actual host events to gate checks, defined failure behavior, verified working-directory and task identity, and tests against the particular host/version. It must identify tool categories it does not intercept. Shell matching does not cover every special tool, connector, delegated worker, UI action, or direct filesystem write; do not advertise universal agent-action enforcement.

The gate cannot create authorization or safely infer the effects of arbitrary shell commands. A hook must not bypass required confirmations, broaden persistent access, or treat a passing evidence record as permission to deploy or publish. New installation or access requires whatever authorization the host and user require.

Until a real adapter is reviewed, enabled with the necessary trust, and observed on its documented coverage, describe this package as a cooperative local evidence gate. Stronger host-enforcement claims remain unsupported.
