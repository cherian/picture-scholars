(function(){
var stage=document.querySelector('.stage');
requestAnimationFrame(function(){stage.classList.add('go')});
// first screen: word card flip and quick check
var flip=stage.querySelector('.flip'),back=stage.querySelector('.vback');
flip.addEventListener('click',function(){var on=back.hidden;back.hidden=!on;stage.classList.toggle('flipped',on);flip.querySelector('span').textContent=on?'Flip back':'Tap to flip'});
var opts=stage.querySelectorAll('.qopt'),qfb=stage.querySelector('.qfb');
opts.forEach(function(o,i){o.addEventListener('click',function(){opts.forEach(function(x){x.setAttribute('aria-checked',x===o)});qfb.textContent=i===0?'Yes. That is the sentence in the book.':'Look at the sentence again.';qfb.classList.toggle('no',i!==0)})});
// Fact or Fib
document.querySelectorAll('.demo.fib').forEach(function(d){var fb=d.querySelector('.fb');d.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var ok=b.dataset.v===d.dataset.answer;d.querySelectorAll('button').forEach(function(x){x.classList.remove('right','wrong');if(x.dataset.v===d.dataset.answer)x.classList.add('right')});if(!ok)b.classList.add('wrong');fb.textContent=fb.dataset[ok?'right':'wrong']})})});
// word card
document.querySelectorAll('.wcard').forEach(function(c){c.addEventListener('click',function(){c.setAttribute('aria-pressed',c.getAttribute('aria-pressed')!=='true')})});
// Boss quiz question: retry a wrong answer, then read the explanation.
document.querySelectorAll('.demo.quiz').forEach(function(d){var ev=d.querySelector('.evidence'),v=d.querySelector('.verdict');d.querySelectorAll('.opts button').forEach(function(b){b.addEventListener('click',function(){var ok=b.dataset.i===d.dataset.answer;if(ok){d.querySelectorAll('.opts button').forEach(function(x){x.classList.remove('wrong');x.classList.toggle('right',x===b);x.disabled=true})}else{b.classList.add('wrong');b.disabled=true}v.textContent=ok?'Correct. '+v.dataset.explanation:'Not quite. Look back at the comic and try again.';ev.hidden=false})})});
// Count visits to the separate coffee service when analytics is available.
document.querySelectorAll('[data-coffee]').forEach(function(link){link.addEventListener('click',function(){if(window.gtag)window.gtag('event','coffee_click',{placement:link.dataset.coffee})})});
})();
