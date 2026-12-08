from adp import Client, Compiler, Entry, NetworkTransport, Server, Signer, Verifier

signer = Signer.generate("local-catalog")
compiler = Compiler(signer)
server = Server()
initial = [Entry("书签", 0, "shu1 qian1", "纸制记页条")]
updated = [Entry("书签", 0, "shu1 qian1", "纸制记页条"), Entry("书签卡", 0, "shu1 qian1 ka3", "新展件")]
server.load_snapshot(compiler.publish(1, initial, "2026-01-01").snapshot_json())
server.load_snapshot(compiler.publish(2, updated, "2026-01-02").snapshot_json())
anchor = Verifier(signer.public_key_pem(), "local-catalog")
transport = NetworkTransport(server)
first = Client(anchor).fetch_all(transport, "书签", 1, want_version=1)
second = Client(anchor).fetch_all(transport, "书签", 1, want_version=2)
assert [entry.key for entry in first] == [("书签", 0)]
assert [entry.key for entry in second] == [("书签", 0), ("书签卡", 0)]
print("Both signed catalog editions can be queried independently after a legitimate insert.")
