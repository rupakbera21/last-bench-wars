"""Verify the browser's downloadable save, reject an invalid backup and restore a valid one."""
exec(open('webqa.py').read())
import json
ev("guest.training=true;guest.avatar=5;guest.wins=3;guest.stars9=10;save5();hub11(5);true")
wait("!!document.getElementById('file11')")
with p.expect_download() as dl:
 ev("export11()")
payload=dl.value.path().read_bytes()
assert json.loads(payload)['guest']['avatar']==5
ev('guest.wins=0;save5();true')
def restore(data):
 p.locator('#file11').set_input_files(dict(name='test.json',mimeType='application/json',buffer=data))
restore(b'{"version":11,"guest":{}}')
wait("!restore11&&document.getElementById('msg11').textContent.length>0")
check("guest.wins===0")
restore(payload);wait("restore11?.wins===3")
check("guest.wins===0")
ev("apply11();true")
p.reload(wait_until='domcontentloaded')
wait("painted")
check("guest.wins===3&&guest.avatar===5&&guest.stars9===10&&guest.training")
assert not errors and not failed
log("PASS export, malformed save, confirmation, reload")
br.close()
