digraph AIWorkflow {
        rankdir=TB;
        bgcolor="transparent";
        node [fontname="Comic Sans MS", fontsize=12];
        edge [fontname="Comic Sans MS", fontsize=10];
      
        subgraph cluster_brain {
          style="filled,rounded,dashed";
          color="#FF6B6B";
          fillcolor="#FFE5E5";
          penwidth=3;
          node [style="filled,rounded", fillcolor="#FFB3BA", color="#FF6B6B", penwidth=2];
          
          ai_think [label="🧠 Home-page: https://matplotlib.org", shape=ellipse];
          ai_generate [label="⚡ Author-email\n Unknown <matplotlib-users@python.org>", shape=box];
          ai_optimize [label="🔧 License\n License agreement for matplotlib versions 1.3.0 and later", shape=diamond];
          
          ai_think -> ai_generate -> ai_optimize;
          label = "Main info";
          fontcolor="#FF6B6B";
          fontsize=14;
        }
        subgraph cluster_tools {
          style="filled,rounded";
          color="#4ECDC4";
          fillcolor="#E8F8F7";
          penwidth=9;
          node [style="filled,rounded", fillcolor="#B3E5E0", color="#4ECDC4", penwidth=2];
          
          preview [label="Version: 3.10.7", shape=tab];
          contourpy [label="contourpy", shape=folder];
          cycler [label="cycler", shape=note];
          fonttools [label="fonttools", shape=component];
          kiwisolver [label="kiwisolver", shape=component];
          numpy [label="numpy", shape=component];
          packaging [label="packaging", shape=component];
          pillow [label="pillow", shape=component];
          pyparsing [label="pyparsing", shape=component];
          pythondateutil [label="python-dateutil", shape=component];
          
          
          preview -> contourpy;
          preview -> cycler;
          preview -> fonttools;
          preview -> kiwisolver;
          preview -> numpy;
          preview -> packaging;
          preview -> pillow;
          preview -> pyparsing;
          preview -> pythondateutil;
          
          label = "🌐 Modules";
          fontcolor="#4ECDC4";
          fontsize=14;
        }
      
        user_input [label="👤 John D. Hunter, Michael Droettboom\n'Create matplotlib'", 
                    shape=house, style="filled,rounded", 
                    fillcolor="#FFE66D", color="#FFB300", penwidth=3];
        
        final_output [label="✨ Summary: Python plotting package\nLocation: C:\Users\zdima\\nAppData\Local\Packages\P\nythonSoftwareFoundati\non.Python.3.13_qbz\n5n2kfra8p0\Lo\ncalCache\nlocal-packa\nges\Python313\site-\npackages", 
                      shape=star, style="filled,rounded", 
                      fillcolor="#95E1D3", color="#00B894", penwidth=3];
      
        user_input -> ai_think [label="Designed", color="#FF6B6B", penwidth=2];
        ai_optimize -> preview [label="Generated Code", color="#4ECDC4", penwidth=2];
        
        contourpy -> final_output [label="", color="#00B894", penwidth=2];
        cycler -> final_output [label="", color="#00B894", penwidth=2];
        fonttools -> final_output [label="", color="#00B894", penwidth=2];
        kiwisolver -> final_output [label="", color="#00B894", penwidth=2];
        numpy -> final_output [label="", color="#00B894", penwidth=2];
        packaging -> final_output [label="", color="#00B894", penwidth=2];
        pillow -> final_output [label="", color="#00B894", penwidth=2];
        pyparsing -> final_output [label="", color="#00B894", penwidth=2];
        pythondateutil -> final_output [label="", color="#00B894", penwidth=2];
      
        final_output -> ai_think [label="Documentation", 
                                 style=dashed, color="#A0A0A0", penwidth=1];
      
        magic1 [label="✨", shape=plaintext, fontsize=20, fontcolor="#FFD93D"];
        magic2 [label="🚀", shape=plaintext, fontsize=20, fontcolor="#6BCF7F"];
        magic3 [label="💫", shape=plaintext, fontsize=20, fontcolor="#4D96FF"];
        
        {rank=same; magic1; ai_generate; magic2}
        {rank=same; magic3; preview}
        
        magic1 -> ai_generate [style=invis];
        magic2 -> ai_generate [style=invis];
        magic3 -> preview [style=invis];
      }