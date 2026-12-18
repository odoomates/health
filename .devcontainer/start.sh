#!/usr/bin/env bash
# Start Odoo 20 with the installable modules of this branch, on a database made at the first start.
# Odoo: http://localhost:8069, admin / admin. Log: /tmp/odoo.log. Again from scratch: drop the
# database "health" (dropdb -h db -U odoo health) and run this script.
set -euo pipefail
cd "$(dirname "$0")/.."
workspace=$(pwd)
extra=/opt/odooapps
export PGPASSWORD=odoo

# om_appointment, for om_health_appointment
if [ ! -d "$extra/om_appointment" ]; then
    git clone -q --depth 1 --filter=blob:none --sparse --branch 20.0 https://github.com/odoomates/odooapps.git "$extra"
    git -C "$extra" sparse-checkout set om_appointment
fi

modules=$(python3 - <<'PY'
import ast, pathlib
names = []
for manifest in sorted(pathlib.Path('.').glob('*/__manifest__.py')):
    if ast.literal_eval(manifest.read_text()).get('installable', True):
        names.append(manifest.parent.name)
print(','.join(names))
PY
)
core=$(python3 -c "import odoo, os; print(os.path.join(list(odoo.__path__)[0], 'addons'))")
cat > /etc/odoo/preview.conf <<CONF
[options]
addons_path = $core,$workspace,$extra
data_dir = /var/lib/odoo
db_host = db
db_user = odoo
db_password = odoo
db_name = health
dbfilter = ^health\$
list_db = False
proxy_mode = True
http_interface = 0.0.0.0
CONF
chown -R odoo: /var/lib/odoo

until pg_isready -q -h db -U odoo; do sleep 1; done
# Odoo runs without the secrets of the codespace
run() { env -i PATH="$PATH" HOME=/var/lib/odoo runuser -u odoo -- odoo -c /etc/odoo/preview.conf "$@"; }
if ! psql -h db -U odoo -lqt | cut -d'|' -f1 | grep -qw health; then
    echo "Installing $modules"
    run -i "$modules" --with-demo --stop-after-init > /tmp/odoo-install.log 2>&1 \
        || { tail -n 40 /tmp/odoo-install.log; exit 1; }
fi
pkill -u odoo -f '/usr/bin/odoo -c' 2>/dev/null || true
setsid nohup bash -c "$(declare -f run); run" > /tmp/odoo.log 2>&1 < /dev/null &
echo "Odoo starts on port 8069 (admin / admin) with: $modules"
