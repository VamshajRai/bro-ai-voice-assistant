(function(){
  var svg = document.getElementById('bars');
  var barCount = 28;
  var radius = 46;
  for(var i=0;i<barCount;i++){
    var angle = (i / barCount) * Math.PI * 2;
    var x1 = 80 + Math.cos(angle) * radius;
    var y1 = 80 + Math.sin(angle) * radius;
    var x2 = 80 + Math.cos(angle) * (radius + 12);
    var y2 = 80 + Math.sin(angle) * (radius + 12);
    var line = document.createElementNS('http://www.w3.org/2000/svg','line');
    line.setAttribute('x1', x1.toFixed(2));
    line.setAttribute('y1', y1.toFixed(2));
    line.setAttribute('x2', x2.toFixed(2));
    line.setAttribute('y2', y2.toFixed(2));
    line.setAttribute('stroke-width', '3');
    line.setAttribute('stroke-linecap', 'round');
    line.setAttribute('class', 'bar');
    line.style.animationDelay = (Math.random()*0.5).toFixed(2) + 's';
    svg.appendChild(line);
  }

  var body = document.body;
  var pill = document.getElementById('statusPill');
  var statusText = document.getElementById('statusText');
  var transcript = document.getElementById('transcript');
  var btnListen = document.getElementById('btnListen');
  var btnSpeak = document.getElementById('btnSpeak');
  var btnIdle = document.getElementById('btnIdle');

  function addLine(tag, text, cls){
    var line = document.createElement('div');
    line.className = 'line ' + cls;
    var tagEl = document.createElement('span');
    tagEl.className = 'tag';
    tagEl.textContent = tag;
    var txtEl = document.createElement('span');
    txtEl.className = 'txt';
    txtEl.textContent = text;
    line.appendChild(tagEl);
    line.appendChild(txtEl);
    transcript.appendChild(line);
    transcript.scrollTop = transcript.scrollHeight;
  }

  function setState(state){
    body.className = 'state-' + state;
    pill.className = 'status-pill' + (state !== 'idle' ? ' ' + state : '');
    statusText.textContent = state.charAt(0).toUpperCase() + state.slice(1);
    btnListen.className = 'pill' + (state === 'listening' ? ' active cyan' : '');
    btnSpeak.className = 'pill' + (state === 'speaking' ? ' active' : '');
    btnIdle.className = 'pill' + (state === 'idle' ? ' active' : '');
  }

  setState('idle');

  var ws = new WebSocket("ws://localhost:8000/ws");

  ws.onmessage = function(event){
    var data = JSON.parse(event.data);
    setState(data.state);
    if (data.text) {
      var cls = data.state === "listening" ? "you" : "bro";
      addLine(cls === "you" ? "you" : "bro", data.text, cls);
    }
  };

  ws.onopen = function(){
    console.log("connected to Bro AI backend");
  };

  ws.onerror = function(err){
    console.log("websocket error - is server.py running?", err);
  };
})();