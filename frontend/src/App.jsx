import { useEffect, useRef, useState } from "react";
import axios from "axios";

function App() {

  const [email, setEmail] = useState("");

  const [password, setPassword] = useState("");

  const [token, setToken] = useState("");

  const [socket, setSocket] = useState(null);

  const [message, setMessage] = useState("");

  const [messages, setMessages] = useState([]);

  const [typingUser, setTypingUser] = useState("");

  const [onlineUsers, setOnlineUsers] = useState([]);

  const [rooms] = useState([
    "general",
    "tech",
    "gaming",
    "random"
  ]);

  const [currentRoom, setCurrentRoom] = useState(
    "general"
  );

  const messagesEndRef = useRef(null);

  // REQUEST BROWSER NOTIFICATION PERMISSION
  useEffect(() => {

    if (
      Notification.permission !== "granted"
    ) {

      Notification.requestPermission();
    }

  }, []);

  // RESTORE TOKEN
  useEffect(() => {

    const savedToken = localStorage.getItem(
      "token"
    );

    if (savedToken) {

      setToken(savedToken);
    }

  }, []);

  // AUTO SCROLL
  useEffect(() => {

    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth"
    });

  }, [messages]);

  // GET CURRENT USER
  const getCurrentUser = () => {

    if (!token) return "";

    try {

      const payload = JSON.parse(
        atob(token.split(".")[1])
      );

      return payload.sub;

    } catch {

      return "";
    }
  };

  // LOGIN
  const login = async () => {

    try {

      const response = await axios.post(
        "${import.meta.env.VITE_API_URL}/auth/login",
        {
          email,
          password
        }
      );

      const jwtToken =
        response.data.access_token;

      setToken(jwtToken);

      localStorage.setItem(
        "token",
        jwtToken
      );

      alert("Login successful");

    } catch (error) {

      console.log(error);

      alert("Login failed");
    }
  };

  // LOGOUT
  const logout = () => {

    localStorage.removeItem("token");

    setToken("");

    setSocket(null);

    setMessages([]);
  };

  // LOAD ONLINE USERS
  const loadOnlineUsers = async () => {

    try {

      const response = await axios.get(
        '${import.meta.env.VITE_API_URL}/presence/online-users'
      );

      setOnlineUsers(
        response.data.online_users
      );

    } catch (error) {

      console.log(error);
    }
  };

  // LOAD ROOM MESSAGES
  useEffect(() => {

    const loadMessages = async () => {

      try {

        setMessages([]);

        const response = await axios.get(
          `${import.meta.env.VITE_API_URL}/messages/${currentRoom}`
        );

        setMessages(
          response.data.messages.reverse()
        );

      } catch (error) {

        console.log(error);
      }
    };

    loadMessages();

  }, [currentRoom]);

  // ONLINE USERS POLLING
  useEffect(() => {

    loadOnlineUsers();

    const interval = setInterval(() => {

      loadOnlineUsers();

    }, 3000);

    return () => clearInterval(interval);

  }, []);

  // WEBSOCKET CONNECTION
  useEffect(() => {

    if (!token) return;

    const ws = new WebSocket(
      `wss://chatnow-8hcf.onrender.com//ws/${currentRoom}?token=${token}`
    );

    ws.onopen = () => {

      console.log("Connected");
    };

    ws.onmessage = (event) => {

      const data = JSON.parse(
        event.data
      );

      console.log(data);

      // CHAT EVENT
      if (data.type === "chat") {

        setMessages((prev) => [
          ...prev,
          data
        ]);

        // BROWSER NOTIFICATION
        if (
          data.sender !== getCurrentUser()
        ) {

          new Notification(
            `#${data.room_id}`,
            {
              body:
                `${data.sender}: ${data.message}`
            }
          );
        }
      }

      // TYPING EVENT
      else if (data.type === "typing") {

        setTypingUser(
          data.sender
        );

        setTimeout(() => {

          setTypingUser("");

        }, 1000);
      }

      // ERROR EVENT
      else if (data.type === "error") {

        alert(data.message);
      }
    };

    setSocket(ws);

    return () => {

      ws.close();
    };

  }, [token, currentRoom]);

  // SEND MESSAGE
  const sendMessage = () => {

    if (
      !socket ||
      !message.trim()
    ) return;

    socket.send(
      JSON.stringify({
        type: "chat",
        message
      })
    );

    setMessage("");
  };

  // SEND TYPING EVENT
  const sendTypingEvent = () => {

    if (!socket) return;

    socket.send(
      JSON.stringify({
        type: "typing"
      })
    );
  };

  return (

    <div className="h-screen bg-gray-100 flex">

      {/* SIDEBAR */}

      <div className="w-1/4 bg-gray-900 text-white p-5 flex flex-col overflow-y-auto">

        <h1 className="text-4xl font-bold mb-10">

          Chat App

        </h1>

        {/* LOGIN */}

        <div className="space-y-4">

          <input
            type="email"
            placeholder="Email"
            className="w-full p-3 rounded bg-gray-800 outline-none"
            onChange={(e) =>
              setEmail(e.target.value)
            }
          />

          <input
            type="password"
            placeholder="Password"
            className="w-full p-3 rounded bg-gray-800 outline-none"
            onChange={(e) =>
              setPassword(e.target.value)
            }
          />

          <button
            onClick={login}
            className="w-full bg-blue-600 hover:bg-blue-700 p-3 rounded"
          >
            Login
          </button>

          <button
            onClick={logout}
            className="w-full bg-red-600 hover:bg-red-700 p-3 rounded"
          >
            Logout
          </button>

        </div>

        {/* ROOMS */}

        <div className="mt-10">

          <h2 className="text-2xl font-semibold mb-4">

            Rooms

          </h2>

          <div className="space-y-2">

            {rooms.map((room, index) => (

              <button
                key={index}
                onClick={() =>
                  setCurrentRoom(room)
                }
                className={`w-full text-left p-3 rounded transition ${
                  currentRoom === room
                    ? "bg-blue-600"
                    : "bg-gray-800 hover:bg-gray-700"
                }`}
              >

                # {room}

              </button>
            ))}

          </div>

        </div>

        {/* ONLINE USERS */}

        <div className="mt-10 flex-1">

          <h2 className="text-2xl font-semibold mb-4">

            Online Users

          </h2>

          <div className="space-y-2">

            {onlineUsers.map((user, index) => (

              <div
                key={index}
                className="bg-gray-800 p-3 rounded flex items-center gap-2"
              >

                <div className="w-3 h-3 bg-green-500 rounded-full"></div>

                <span>{user}</span>

              </div>
            ))}

          </div>

        </div>

      </div>

      {/* CHAT SECTION */}

      <div className="flex-1 flex flex-col">

        {/* HEADER */}

        <div className="bg-white shadow p-5">

          <h2 className="text-3xl font-bold">

            # {currentRoom}

          </h2>

        </div>

        {/* MESSAGES */}

        <div className="flex-1 overflow-y-auto p-5 space-y-4">

          {messages.map((msg, index) => {

            const isCurrentUser =
              msg.sender === getCurrentUser();

            return (

              <div
                key={index}
                className={`flex ${
                  isCurrentUser
                    ? "justify-end"
                    : "justify-start"
                }`}
              >

                <div
                  className={`p-4 rounded-2xl shadow max-w-xl ${
                    isCurrentUser
                      ? "bg-blue-600 text-white"
                      : "bg-white text-black"
                  }`}
                >

                  <div className="font-bold text-sm">

                    {msg.sender}

                  </div>

                  <div className="mt-2">

                    {msg.message}

                  </div>

                  <div className="text-xs mt-2 opacity-70">

                    {msg.timestamp
                      ? new Date(
                          msg.timestamp
                        ).toLocaleTimeString()
                      : ""}

                  </div>

                </div>

              </div>
            );
          })}

          <div ref={messagesEndRef}></div>

        </div>

        {/* TYPING */}

        {typingUser && (

          <div className="px-5 pb-2 text-gray-500">

            {typingUser} is typing...

          </div>
        )}

        {/* INPUT */}

        <div className="bg-white p-5 flex gap-3 border-t">

          <input
            type="text"
            value={message}
            placeholder="Type message..."
            className="flex-1 border rounded-xl p-3 outline-none"
            onChange={(e) => {

              setMessage(e.target.value);

              sendTypingEvent();
            }}
            onKeyDown={(e) => {

              if (e.key === "Enter") {

                sendMessage();
              }
            }}
          />

          <button
            onClick={sendMessage}
            className="bg-blue-600 hover:bg-blue-700 text-white px-8 rounded-xl"
          >
            Send
          </button>

        </div>

      </div>

    </div>
  );
}

export default App;