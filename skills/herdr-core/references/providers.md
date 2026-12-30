# Integração local das CLIs

OpenCode usa `$HOME/.opencode/bin/opencode`, pois o PATH do Herdr pode diferir
do shell interativo. Confira a ajuda da CLI instalada ao alterar comandos nos
templates.

Os templates versionados em `assets/templates` são ligados ao diretório de
templates do Herdr. Para instalar ou restaurar os links, execute
`~/.agents/skills/herdr-core/scripts/install-templates.sh`. O instalador
preserva entradas existentes e informa conflitos. Os links apontam para o
checkout atual; mover o checkout os quebra.
