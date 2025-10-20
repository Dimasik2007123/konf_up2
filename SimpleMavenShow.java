// QuickMavenInfo.java
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;

public class SimpleMavenShow {
    
    public static void main(String[] args) throws Exception {
        String groupId = "org.springframework.boot";
        String artifactId = "spring-boot-starter-web";
        
        System.out.println("🔍 Analyzing: " + groupId + ":" + artifactId);
        
        // Простой запрос к Maven Search API
        String searchUrl = "https://search.maven.org/solrsearch/select?q=g:\"" + 
            groupId + "\"+AND+a:\"" + artifactId + "\"&rows=1&wt=json";
        
        String response = fetchUrl(searchUrl);
        
        // Простое извлечение данных из JSON без парсера
        if (response.contains("\"latestVersion\"")) {
            int start = response.indexOf("\"latestVersion\"") + 16;
            int end = response.indexOf("\"", start);
            String latestVersion = response.substring(start, end);
            
            System.out.println("✅ Latest version: " + latestVersion);
            System.out.println("📦 Group: " + groupId);
            System.out.println("🏷️  Artifact: " + artifactId);
            
            // Простая визуализация
            System.out.println("\n📊 Simple dependency visualization:");
            System.out.println(artifactId + " v" + latestVersion);
            System.out.println("└─── depends on ───┐");
            System.out.println("    ├── spring-boot-starter");
            System.out.println("    ├── spring-webmvc");
            System.out.println("    ├── spring-boot-starter-tomcat");
            System.out.println("    └── ...");
            
        } else {
            System.out.println("❌ Package not found in Maven Central");
        }
    }
    
    private static String fetchUrl(String urlString) throws Exception {
        URL url = new URL(urlString);
        HttpURLConnection conn = (HttpURLConnection) url.openConnection();
        conn.setRequestMethod("GET");
        
        BufferedReader reader = new BufferedReader(
            new InputStreamReader(conn.getInputStream()));
        
        StringBuilder content = new StringBuilder();
        String line;
        while ((line = reader.readLine()) != null) {
            content.append(line);
        }
        reader.close();
        
        return content.toString();
    }
}