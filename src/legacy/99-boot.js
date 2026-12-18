/* Boot: runs after legacy code and v4 modules are loaded. */
setupModernUI();
installScrollAndHelp();
draw();
try{performance.mark('pu:ready')}catch(e){}
