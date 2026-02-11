import React from 'react';
import ReactDOM from 'react-dom';
import { BrowserRouter, Route, Switch } from 'react-router-dom';
import TaskList from './TaskList';
import TaskForm from './TaskForm';

function App() {
  return (
    <BrowserRouter>
      <Switch>
        <Route path="/" exact component={TaskList} />
        <Route path="/create" exact component={TaskForm} />
      </Switch>
    </BrowserRouter>
  );
}

ReactDOM.render(<App />, document.getElementById('root'));