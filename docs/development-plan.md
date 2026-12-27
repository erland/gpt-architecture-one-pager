# Utvecklingsplan – Architecture One Pager

## Ursprung

Befintlig version 1.0.0 och tidigare migration till GPT Byggaren 1.5.0 bevaras, inklusive canonical åttastegsinstruktion, fem Knowledge-filer och regressionsfall.

## Migration till 1.6.33

1. Inventera befintliga källor och beroenden – genomfört.
2. Mappa projektmodell till fem moderna runtime-mål – genomfört.
3. Verifiera och installera motorn 1.6.33 – genomfört.
4. Bygg fem runtime-distributioner samt projekt-ZIP – genomfört.
5. Uppdatera dokumentation, tester och hygiene – genomfört.
6. Verifiera GitHub Actions, import i OpenAI Plugin och övriga runtime-värdar – återstår.

## Förvaltning

Långsiktig versionshistorik i GitHub. Innan release krävs bygg- och distributionskontroll samt körning av faktiska one-pager-scenarier där värd-API:er och webbsökning är tillgängliga.

## Migration till 1.7.1

Se [migrationsplanen](gpt-builder-1.7.1-migration.md). Lokal byggverifiering passerade; nästa steg är CI och faktiska hosttester.
