# Migration till GPT Byggaren 1.7.1

Bas: main 4b72f5fab6f8f3903e892e6547e89dd222cb736e; senaste befintliga tagg v1.3.2. Föreslagen produktversion 1.4.0 (ny Claude Plugin-distribution). VERSION låg tidigare kvar på 1.0.0.

1. Inventering: befintlig modulär kärna och en sammanhållen Skill; fem Knowledge-filer, tre exempel, tolv regressionsfall och åtta acceptansfixtures.
2. Projektmodell: bevara canonical källa byte för byte. Aktivera Claude Plugin som sjätte mål och runtime target contract 2. Ta bort felaktiga äldre OpenCode skill-definitioner. Deklarera de befintliga frivilliga referenserna för den enda skillen.
3. Motor: originalmotorns självtest (63 filer, SHA-256, installation och smoke-build) passerade. Oförändrade installerade bygg- och valideringsskript versionslåsta i repo. Projektets Python-filer är bygg-/test-/acceptansverktyg, inte obligatoriska runtimeverktyg. Ingen Engine ZIP behövs.
4. Distributioner: bygg och validera projekt-ZIP plus sex peer-distributioner. Projekt-ID och ZIP-namn utan gpt-prefix. En enda Skill innebär att en start-router är överflödig.
5. Dokumentation/filhygien: uppdatera README, PROJECT, STATUS, statusmodell, utvecklingsplan, runtimeinventering och CI. Äldre bygg-/valideringsskript under scripts/ och legacy-build-scripts/ behålls för historik; endast CI:s uttalade moderna byggkedja stöds. Ingen borttagning utan verifierad funktionell ersättning. Historisk Custom GPT-konfiguration behålls inaktiv.
6. Slutverifiering: kanonisk lint (0 fel, 0 varningar), 12 regressionskontrakt, 8 acceptansfixtures, runtimeinventarium, distributionskontroller och aktuell leveransvalidering passerade lokalt. GitHub Actions och faktisk import, webbsökning, export och live-modellsvar i värdmiljöerna återstår.

Domänbeteende och källspårbarhetsregler är oförändrade. Runtimeparitet är inte fastställd av ZIP-validering.
