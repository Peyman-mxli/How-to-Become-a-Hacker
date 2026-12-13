# Postman — GUI and automation
Reuse existing Windows app. For Linux download matching x64/arm64 from official site, verify publisher and archive, then in Downloads run tar -tzf ARCHIVE to inspect paths, tar -xzvf ARCHIVE to extract, cd Postman, ./Postman. Replace ARCHIVE with exact downloaded filename. -t list, -x extract, -z gzip, -v verbose, -f file. Do not run app as root. Signed-out lightweight client can send local requests; features differ from signed-in workspaces. Signing in can migrate history to cloud workspace, so keep secrets out of history and review privacy.

## GUI lab
Start fixture. Create GET request http://127.0.0.1:8766/health; Headers add Accept: application/json; Send; inspect status, time, size, Headers and Pretty/Raw body. Next GET /search with Params q=demo. Next POST /items with Body > raw > JSON {"title":"demo"}. Expected 201. Authorization tab can configure bearer/basic; use only dummy token with local /auth. Body form-data can send synthetic file to /upload. Save requests only in approved local collection; no real secrets in examples.
If supported in signed-in collection, add post-response test:
```javascript
pm.test("Health is OK", function () {
  pm.response.to.have.status(200);
  pm.expect(pm.response.json().status).to.eql("ok");
});
```
Use on health request only. CLI supports automation; consult installed postman --help, postman collection run --help and official current docs for collection input/account requirements. REST uses resource endpoints, GraphQL uses query documents, gRPC uses service definitions and protobuf. Source urlscan.io search is external; never submit confidential URL or token. Troubleshoot local agent vs web client, method, headers, body, proxy and TLS trust. Close test app; no installation or cloud sync done.
References https://www.postman.com/downloads/ ; https://learning.postman.com/docs/getting-started/basics/using-api-client/ ; https://learning.postman.com/docs/postman-cli/postman-cli-installation/
