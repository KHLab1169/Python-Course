# Examples for P8.2

## Worked example: Sending bytes and errors over XML-RPC

File contents are bytes, which XML-RPC sends wrapped in Binary; read them back with .data. Raising a Fault on the server makes the same Fault appear in the client, with its code and message.

## Example 1: Two peers, one fetch

Alice did not have the recipe, so her node asked the peers it knew. The switched-off peer raised a connection error, which was treated as "could not help", and Bob's node returned the bytes wrapped in Binary. A missing file comes back as False after every peer was asked.

## Example 2: Errors that cross the network

The ZeroDivisionError happened on the server and arrived as a Fault whose message names it. A peer that is not running raises an OSError (here ConnectionRefusedError) on the client side instead. A peer-to-peer program must expect both.
