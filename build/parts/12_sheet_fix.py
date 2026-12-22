# Telemóvel: janelas em folha (onboarding, checkout...) por cima da barra de separadores,
# altura limitada ao ecrã visível e botões do rodapé sempre à vista
SHEETFIX = '''
<style>
@media(max-width:760px){
 .modal{z-index:70!important}
 body:has(.modal.on) .tabbar{visibility:hidden}
 .modal>.card,.modal>form.card{max-height:calc(100vh - 12px)!important;max-height:calc(100dvh - 12px)!important;overflow-y:auto;overscroll-behavior:contain;-webkit-overflow-scrolling:touch}
 .modal>.card:has(>.onbf),.modal>form.card:has(>.onbf){padding-bottom:0!important}
 .modal .onbf{position:sticky;bottom:0;z-index:2;padding-bottom:calc(14px + env(safe-area-inset-bottom))!important;box-shadow:0 -8px 18px -12px #0006}
 .modal .onbf .btn{min-height:48px;flex:1}
 .modal .onbf .btn[style*="visibility:hidden"]{flex:0 0 0;padding:0;min-width:0;overflow:hidden}
 .modal .obg{gap:10px}
}
</style>
</head>'''
R('</style>\n</head>', '</style>'+SHEETFIX)

# No Início o cartão "Para começar" já pede o plano: não repetir o aviso
R("if(!S.plan&&!S.isAdmin)h+=`<div class=\"bnr\"><span class=\"bic\">${ic('spark',18)}</span><div class=\"bt\"><b>Escolhe o teu plano para começar</b>",
  "if(!S.plan&&!S.isAdmin&&S.sTab!=='painel')h+=`<div class=\"bnr\"><span class=\"bic\">${ic('spark',18)}</span><div class=\"bt\"><b>Escolhe o teu plano para começar</b>")

# Telemóvel: cartões a toda a largura, margens laterais curtas
EDGE = '''
<style>
@media(max-width:760px){
 body{padding:0!important}
 .page{padding-left:10px!important;padding-right:10px!important}
}
</style>
</head>'''
R('</style>\n</head>', '</style>'+EDGE)
