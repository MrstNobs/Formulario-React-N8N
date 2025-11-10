import { useState } from 'react';
import './App.css';

function App() {
  // Dados de armazeamento em Estados do React
  const [nome, setNome] = useState('');
  const [idade, setIdade] = useState('');
  const [email, setEmail] = useState('');

  const EnviarForm = async (e) => {
    e.preventDefault(); // Não carrega a página

    // Criando um objeto
    const data = {nome, idade, email};

    try{
      //enviando a requisição para o python em formato json
      const URL = import.meta.env.VITE_API_URL;
      const requisicao = await fetch(URL, {
        method: 'POST',
        headers: {'content-type': 'application/json'},
        body: JSON.stringify(data)
      } );

      
      const resultado = await requisicao.json();
      if (resultado.success){
        alert(resultado.message);
      } else{
        alert(resultado.message);
      }
      

      // // Validadção se a requisição esta correta
      // if(requisicao.ok){
      //   alert('Formulário enviado com sucesso!');
      // } else{
      //   alert('Erro ao enviar o formulário.');
      // }
    } catch(e) {
      console.error('Error', e);
    }
  }


  return (
    <>
      <div className='container-main'>
        <form onSubmit={EnviarForm}>
          <fieldset>

            <legend> Bem-vindo </legend>

            <div className='inputBox'>
              <p>Qual o seu nome completo?</p>
              <input 
                type='text' 
                id='nome' 
                placeholder='Digite aqui'
                value={nome}
                onChange={(e)=> setNome(e.target.value)}
              >
              </input>
            </div>

            <div className='inputBox'>
              <p>Quantos anos tem?</p>
              <input 
                type='num' 
                id='idade' 
                placeholder='Digite aqui'
                value={idade}
                onChange={(e)=>setIdade(e.target.value)}
              ></input>
            </div>

            <div className='inputBox'>
              <p>Qual o email?</p>
              <input 
                type='email' 
                id='email' 
                placeholder='Digite aqui'
                value={email}
                onChange={(e)=>setEmail(e.target.value)}
              ></input>
            </div>

            <button type='submit'>Enviar</button>

          </fieldset>
        </form>
      </div>
    </>
  )
}

export default App
