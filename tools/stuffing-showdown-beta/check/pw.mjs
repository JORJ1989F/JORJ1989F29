import {createRequire} from 'module';const rq=createRequire('/opt/node-tools/node_modules/');
export const {chromium}=rq('playwright');
export const launch=(o={})=>chromium.launch({executablePath:'/home/claude/tools/chrome/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox','--mute-audio','--autoplay-policy=no-user-gesture-required','--disable-background-timer-throttling',...(o.args||[])],env:{PATH:process.env.PATH,HOME:process.env.HOME}});
