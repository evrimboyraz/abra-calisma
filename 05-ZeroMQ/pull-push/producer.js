const zeromq = require("zeromq");

async function runProducer() {
  const socket = new zeromq.Push();

  await socket.bind("tcp://127.0.0.1:9000");
  console.log("Producer veri gönderme işlemi için hazır...");

  await socket.send("Bu bilgi producer'dan geldi!");
  console.log("Mesaj gönderildi.");

  socket.close();
}

runProducer();