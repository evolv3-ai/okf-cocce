# Actions

The action is the last part of a capability identifier: `compute_instance_stop` is the action `stop` on `compute_instance`. A bundle takes its actions from this vocabulary where one fits, so that the same verb means the same thing in every bundle.

The vocabulary is a recommendation. The profile declares `action` as free text and lint accepts any value. A bundle that needs another action adds a short verb and says what it does in the capability that uses it.

## Read actions

- `read`
- `list`
- `search`
- `get`
- `watch`
- `subscribe`
- `export`

## Write actions

- `create`
- `update`
- `delete`
- `patch`
- `apply`
- `configure`
- `install`
- `uninstall`
- `archive`
- `restore`

## Operational actions

- `execute`
- `invoke`
- `run`
- `provision`
- `deprovision`
- `deploy`
- `rollback`
- `restart`
- `scale`
- `backup`
- `restore`
- `promote`
- `release`
- `start`
- `stop`
- `terminate`

## Validation and quality actions

- `validate`
- `lint`
- `test`
- `scan`
- `verify`
- `diagnose`
- `remediate`
- `compare`
- `summarize`

## Security actions

- `authenticate`
- `authorize`
- `approve`
- `deny`
- `rotate`
- `resolve_secret`
- `sign`
- `attest`
- `redact`

## Lifecycle actions

- `enable`
- `disable`
- `pause`
- `resume`
- `deprecate`
- `migrate`
- `sync`
- `generate`

## Notes

- `start`, `stop` and `terminate` were added for the compute category ([DEC-0002](../knowledge/base/decisions/DEC-0002-follow-unified-api-drift.md)).
- `restore` is in two groups: it brings back something archived, and it brings a system back from a backup.
- The group of an action does not set the access class of a capability. A capability states its own `access`, `mutates_state`, `destructive` and `idempotent`: see [COCCE](cocce.md).
