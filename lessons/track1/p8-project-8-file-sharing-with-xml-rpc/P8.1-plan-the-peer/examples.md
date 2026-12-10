# Examples for P8.1

## Worked example: A function call that crosses the network

Server and client run in one script here so you can see both halves at once. Normally they are separate programs, often on separate computers.

## Example 1: A function call that crosses the network

The client calls `add` and `describe` as if they were local, but they run in the server (here a thread with its own port). Dictionaries and lists travel both ways. Port 0 asks the system for any free port, which suits tests.

## Example 2: Looking for a file among friends, without looping forever

Each query carries the list of peers already asked, so nobody is asked twice and the search cannot go round in circles between friends. The length check limits how far it spreads. In the real program, each step would be an XML-RPC call to the friend's peer.
