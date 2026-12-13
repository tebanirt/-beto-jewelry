---
name: beto-site-paiements
description: Règles du site betojewelry.com côté vente : formulaire « Commencer mon design », prix affichés et pricing_config, dépôt de 250 $ + taxes et Stripe (/api/depot, webhook, liens de paiement de /admin/clients), taxes sur les paiements, Affirm et Klarna, publicité du crédit (OPC), barre « Réserver », provenance des leads. À charger avant de toucher au formulaire, aux paiements ou à un texte qui parle de prix, de dépôt ou de crédit.
---

# Site, prix et paiements

Lis en entier `docs/brief/03bis-site-paiements.md` (§3bis) avant de travailler. Pour la direction visuelle : `docs/design-brief.md`. Pour la facturation et les soumissions PDF : `docs/brief/05-facturation.md`.

Rappels : jamais de coût ni de marge dans le code envoyé au navigateur (le dépôt est public) ; prix avant taxes ; aucune mise en ligne sur `main` sans l'accord de Rayane (§2).
