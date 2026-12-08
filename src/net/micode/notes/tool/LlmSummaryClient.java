package net.micode.notes.tool;

import net.micode.notes.BuildConfig;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;

/**
 * 调用 DeepSeek Chat Completions，为便签生成一句中文摘要。
 * Key 通过构建参数注入，不写入源码。
 */
public final class LlmSummaryClient {
    private static final String ENDPOINT = "https://api.deepseek.com/chat/completions";
    private static final String MODEL = "deepseek-chat";

    private LlmSummaryClient() {
    }

    static String buildPrompt(String text) {
        return "请用一句中文总结下面便签的核心内容，只输出摘要：\n" + text;
    }
    public static String summarize(String text) throws Exception {
        String key = BuildConfig.DEEPSEEK_API_KEY;
        if (key == null || key.trim().isEmpty()) {
            throw new IllegalStateException("未配置 DEEPSEEK_API_KEY");
        }
        if (text == null || text.trim().isEmpty()) {
            throw new IllegalArgumentException("便签内容为空");
        }

        JSONObject message = new JSONObject();
        message.put("role", "user");
        message.put("content", buildPrompt(text));

        JSONArray messages = new JSONArray();
        messages.put(message);

        JSONObject payload = new JSONObject();
        payload.put("model", MODEL);
        payload.put("messages", messages);
        payload.put("temperature", 0.3);
        payload.put("max_tokens", 120);

        HttpURLConnection connection = (HttpURLConnection) new URL(ENDPOINT).openConnection();
        connection.setRequestMethod("POST");
        connection.setConnectTimeout(10000);
        connection.setReadTimeout(20000);
        connection.setDoOutput(true);
        connection.setRequestProperty("Content-Type", "application/json; charset=utf-8");
        connection.setRequestProperty("Authorization", "Bearer " + key);

        try (OutputStream output = connection.getOutputStream()) {
            output.write(payload.toString().getBytes(StandardCharsets.UTF_8));
        }

        int code = connection.getResponseCode();
        InputStream stream = code >= 200 && code < 300
                ? connection.getInputStream() : connection.getErrorStream();
        StringBuilder response = new StringBuilder();
        if (stream != null) {
            try (BufferedReader reader = new BufferedReader(
                    new InputStreamReader(stream, StandardCharsets.UTF_8))) {
                String line;
                while ((line = reader.readLine()) != null) {
                    response.append(line);
                }
            }
        }
        connection.disconnect();

        if (code < 200 || code >= 300) {
            throw new IllegalStateException("模型请求失败：HTTP " + code);
        }

        JSONObject root = new JSONObject(response.toString());
        JSONArray choices = root.optJSONArray("choices");
        if (choices == null || choices.length() == 0) {
            throw new IllegalStateException("模型没有返回内容");
        }
        JSONObject first = choices.getJSONObject(0);
        JSONObject reply = first.optJSONObject("message");
        String content = reply == null ? "" : reply.optString("content", "");
        if (content.trim().isEmpty()) {
            throw new IllegalStateException("模型返回空摘要");
        }
        return content.trim();
    }
}

