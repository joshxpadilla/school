@extends('app')

@section('content')
    <h1>Home page</h1>
    @foreach ($names as $name)
        {{ $name }} - {!! $name !!}<br>
    @endforeach
@endsection
