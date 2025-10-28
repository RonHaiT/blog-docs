## rem适配
   ```js
   (function(){
      var styleNode = document.createElement("style");
      var w = document.documentElement.clientWidth/16;
      styleNode.innerHTML = "html{font-size:"+w+"px!improant}";
      document.head.appendChild(styleNode)
    })() 
   ```

# viewport 适配
  ```html
  <html>
    <head>
      <meta charset="utf-8">
	    <meta name="viewport" content="with=device-width ">
    </head>
  </html>
  ```
  ```js
  
    (function(){
      var targetW =640;
      var scale = document.documentElement.clientWidth/targetW;
      var meta = document.querySelector("meta[name='viewport']");
      meta.content="initial-scale="+scale+",minimum-scale="+scale+"maximum-scale="+scale+",user-scalable=no";
    }())
  ```
