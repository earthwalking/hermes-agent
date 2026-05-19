From: earthwalking
Subject: fix(doctor): alibaba-coding-plan /models probe returns HTTP 404

Add supports_health_check=False to the alibaba-coding-plan provider
profile. The Coding Plan endpoint (coding-intl.dashscope.aliyuncs.com/v1)
does not support the /models REST API — it only exposes /chat/completions
for inference. Without this flag, hermes doctor sends a GET to
{base_url}/models and receives HTTP 404, displaying a false-positive
warning even though the provider is fully functional.

This is the same pattern used for MiniMax (China) in the doctor's static
provider list.

diff --git a/plugins/model-providers/alibaba-coding-plan/__init__.py b/plugins/model-providers/alibaba-coding-plan/__init__.py
index 607439a36..13788a3c0 100644
--- a/plugins/model-providers/alibaba-coding-plan/__init__.py
+++ b/plugins/model-providers/alibaba-coding-plan/__init__.py
@@ -16,6 +16,7 @@ alibaba_coding_plan = ProviderProfile(
     env_vars=("ALIBABA_CODING_PLAN_API_KEY", "DASHSCOPE_API_KEY", "ALIBABA_CODING_PLAN_BASE_URL"),
     base_url="https://coding-intl.dashscope.aliyuncs.com/v1",
     auth_type="api_key",
+    supports_health_check=False,  # /models endpoint not supported on coding tier
 )
 
 register_provider(alibaba_coding_plan)
