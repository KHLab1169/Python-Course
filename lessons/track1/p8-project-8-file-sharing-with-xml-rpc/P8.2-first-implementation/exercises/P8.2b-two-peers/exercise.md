# Two peers

Run two peers on different ports with different folders and fetch a file from one to the other.

## Hints

- Create two Node objects with different ports and different folders, and serve each with its own SimpleXMLRPCServer.
- To run both servers in one program, start each serve_forever in a threading.Thread with daemon=True.
- Put a file in the second folder, call hello on the first peer with the second peer's URL, then call fetch on the first peer with its own secret and check the first folder.

## Explanation

Running both peers as threads in one script is a convenient way to test, and the comment shows how to do the same with three terminals. The first peer does not have the file, so its query passes the request on to the peer it was introduced to, which sends the bytes back. Notice that you only ever talk to your own peer: it does the searching for you.

## Checklist

- Run two peers on different ports with different folders and fetch a file from one to the other
- The file ends up in the first peer's folder with the same content
- Each peer has its own port and folder
- It runs from a fresh start without errors
